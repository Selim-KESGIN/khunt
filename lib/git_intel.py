"""
Git Intelligence Engine — Kod evrimi analizi.
GitPython kullanarak commit gecmisi, blame, changelog.

Analizler:
  - blame(func_name)        → Bu fonksiyonu en son kim, ne zaman degistirdi?
  - history(func_name)      → Fonksiyonun commit gecmisi (ne zaman eklendi, degisti?)
  - churn(top_n)            → En cok degisen dosyalar (churn rate)
  - recent_changes(days)    → Son N gundeki degisiklikler
  - changelog(since_commit) → O commit'ten bu yana degisenler
  - author_stats()          → Kim ne kadar kod yazmis?
  - risk_by_churn()         → Churn × complexity = en riskli dosyalar

Gereksinim: pip install GitPython

Kullanim:
    gi = GitIntel("/path/to/repo")
    report = gi.blame("generate")
    report = gi.history("generate")
    report = gi.changelog("HEAD~10..HEAD")
"""

import logging
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

try:
    import git

    HAS_GIT = True
except ImportError:
    HAS_GIT = False


class GitIntel:
    """Git tabanli kod evrim analizi.

    GitPython ile repo uzerinde:
      - Blame: satir bazinda son degisiklik
      - Log: commit gecmisi
      - Diff: iki commit arasi fark
      - Churn: dosya bazinda degisiklik frekansi
    """

    def __init__(self, repo_path: str = ".") -> None:
        if not HAS_GIT:
            raise ImportError("GitPython kurulu degil. pip install GitPython")
        self.repo_path = str(Path(repo_path).resolve())
        try:
            self.repo = git.Repo(self.repo_path, search_parent_directories=True)
        except git.InvalidGitRepositoryError:
            from exceptions import ConfigError

            raise ConfigError(f"Git reposu bulunamadi: {self.repo_path}")
        self.repo_root = Path(self.repo.working_dir)

    # ------------------------------------------------------------------
    # Blame
    # ------------------------------------------------------------------

    def blame(self, func_name: str, file_hint: Optional[str] = None) -> Dict[str, Any]:
        """Bir fonksiyonun blame bilgisini getir."""
        file_path = self._find_function_file(func_name, file_hint)
        if not file_path:
            return {"error": f"'{func_name}' reposunda bulunamadi"}

        rel_path = str(Path(file_path).relative_to(self.repo_root))

        try:
            blames = list(self.repo.blame_incremental("HEAD", rel_path))
        except Exception as e:
            logger.warning(f"Blame error for '{func_name}': {e}")
            return {"error": f"Blame hatasi: {e}"}

        start, end = self._find_function_lines(file_path, func_name)
        func_blames = self._filter_blames(blames, start, end)

        if not func_blames:
            return {"error": f"'{func_name}' blame bilgisi alinamadi"}

        last = func_blames[-1]
        authors = set(b.commit.author.name for b in func_blames)  # type: ignore[attr-defined]

        return {
            "function": func_name,
            "file": rel_path,
            "lines": f"{start}-{end}",
            "line_count": end - start + 1,
            "last_modified": datetime.fromtimestamp(
                last.commit.committed_date  # type: ignore[attr-defined]
            ).isoformat(),
            "last_author": last.commit.author.name,  # type: ignore[attr-defined]
            "last_commit": last.commit.hexsha[:8],  # type: ignore[attr-defined]
            "last_message": last.commit.message.strip()[:120],  # type: ignore[attr-defined]
            "total_contributors": len(authors),
            "contributors": list(authors),
            "total_commits_touching": len(set(b.commit.hexsha for b in func_blames)),  # type: ignore[attr-defined]
        }

    def _filter_blames(self, blames: List[Any], start: int, end: int) -> List[Any]:
        """Ilgili blame satirlarini filtreler."""
        func_blames = []
        for b in blames:
            if not b.linenos:
                continue
            if any(lineno in b.linenos for lineno in range(start, end + 1)):
                func_blames.append(b)
        return func_blames

    # ------------------------------------------------------------------
    # History
    # ------------------------------------------------------------------

    def history(self, func_name: str, max_commits: int = 10) -> List[Dict[str, Any]]:
        """Fonksiyonun commit gecmisi."""
        file_path = self._find_function_file(func_name)
        if not file_path:
            return []

        rel_path = str(Path(file_path).relative_to(self.repo_root))
        start, end = self._find_function_lines(file_path, func_name)

        commits: list[Any] = []
        try:
            for commit in self.repo.iter_commits(paths=rel_path, max_count=50):
                if len(commits) >= max_commits:
                    break
                self._collect_commit_hunks(commits, commit, rel_path, start, end)
        except Exception as e:
            logger.warning(f"History hatasi: {e}")

        return commits

    def _collect_commit_hunks(
        self,
        commits: list[Dict[str, Any]],
        commit: Any,
        rel_path: str,
        start: int,
        end: int,
    ) -> None:
        try:
            diff = commit.diff(
                commit.parents[0] if commit.parents else None, paths=rel_path
            )
            for d in diff:
                self._process_single_diff(commits, commit, d, rel_path, start, end)
        except Exception as e:
            logger.debug(f"History diff parse error: {e}", exc_info=True)

    def _process_single_diff(
        self,
        commits: list[Dict[str, Any]],
        commit: Any,
        d: Any,
        rel_path: str,
        start: int,
        end: int,
    ) -> None:
        if d.a_path != rel_path and d.b_path != rel_path:
            return
        diff_text = d.diff.decode("utf-8", errors="replace") if d.diff else ""
        self._check_hunks(commits, commit, diff_text, start, end)

    def _check_hunks(
        self,
        commits: list[Dict[str, Any]],
        commit: Any,
        diff_text: str,
        start: int,
        end: int,
    ) -> None:
        for hunk in self._parse_hunks(diff_text):
            h_start, h_count = hunk
            if not self._overlaps(start, end, h_start, h_start + h_count):
                continue
            commits.append(
                {
                    "hash": commit.hexsha[:8],
                    "author": commit.author.name,
                    "date": datetime.fromtimestamp(commit.committed_date).isoformat(),
                    "message": commit.message.strip()[:100],
                    "changed_lines": h_count,
                }
            )
            return

    # ------------------------------------------------------------------
    # Changelog
    # ------------------------------------------------------------------

    def changelog(
        self, since: str = "HEAD~10..HEAD", max_entries: int = 20
    ) -> List[Dict[str, Any]]:
        """Iki commit/referans arasindaki degisiklikleri listele."""
        try:
            commits = list(self.repo.iter_commits(since, max_count=50))
        except Exception as e:
            logger.warning(f"Git revision error: {e}")
            return [{"error": f"Git revizyon hatasi: {e}"}]

        changes: Dict[str, dict[str, Any]] = defaultdict(
            lambda: {"additions": 0, "deletions": 0, "commits": 0, "authors": set()}
        )

        for commit in commits[:30]:
            self._process_changelog_commit(commit, changes)

        return self._build_changelog_result(changes, max_entries)

    def _process_changelog_commit(
        self, commit: Any, changes: Dict[str, dict[str, Any]]
    ) -> None:
        if not commit.parents:
            return
        try:
            diff = commit.diff(commit.parents[0])
            for d in diff:
                self._process_changelog_diff(d, commit, changes)
        except Exception as e:
            logger.debug(f"Changelog diff error: {e}", exc_info=True)

    def _process_changelog_diff(
        self, d: Any, commit: Any, changes: Dict[str, dict[str, Any]]
    ) -> None:
        path = d.b_path or d.a_path
        if not path or not path.endswith((".py", ".js", ".ts", ".go", ".rs", ".java")):
            return

        ch = changes[path]
        ch["commits"] += 1
        ch["authors"].add(commit.author.name)

        if not d.diff:
            return
        diff_text = (
            d.diff.decode("utf-8", errors="replace")
            if isinstance(d.diff, bytes)
            else d.diff
        )
        ch["additions"] += diff_text.count("\n+") - diff_text.count("\n+++")
        ch["deletions"] += diff_text.count("\n-") - diff_text.count("\n---")

    def _build_changelog_result(
        self, changes: Dict[str, dict[str, Any]], max_entries: int
    ) -> List[Dict[str, Any]]:
        result = []
        sorted_changes = sorted(
            changes.items(), key=lambda x: x[1]["commits"], reverse=True
        )
        for path, ch in sorted_changes:
            if len(result) >= max_entries:
                break
            result.append(
                {
                    "file": path,
                    "commits": ch["commits"],
                    "additions": ch["additions"],
                    "deletions": ch["deletions"],
                    "net_change": ch["additions"] - ch["deletions"],
                    "authors": list(ch["authors"]),
                }
            )
        return result

    # ------------------------------------------------------------------
    # Churn & Risk
    # ------------------------------------------------------------------

    def churn(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """En cok degisen dosyalar (churn rate)."""
        file_commits: Dict[str, int] = defaultdict(int)

        for commit in self.repo.iter_commits(max_count=200):
            self._collect_churn_from_commit(commit, file_commits)

        ranked = sorted(file_commits.items(), key=lambda x: x[1], reverse=True)
        return [{"file": path, "commits": count} for path, count in ranked[:top_n]]

    def _collect_churn_from_commit(
        self, commit: Any, file_commits: Dict[str, int]
    ) -> None:
        if not commit.parents:
            return
        try:
            diff = commit.diff(commit.parents[0])
            for d in diff:
                path = d.b_path or d.a_path
                if path:
                    file_commits[path] += 1
        except Exception as e:
            logger.debug(f"Churn diff error: {e}", exc_info=True)

    def risk_by_churn(
        self, complexity_map: Optional[Dict[str, int]] = None
    ) -> List[Dict[str, Any]]:
        """Churn × complexity = risk skoru."""
        churn_data = {c["file"]: c["commits"] for c in self.churn(top_n=50)}
        risks = []

        for file_path, commits in churn_data.items():
            cc = (complexity_map or {}).get(file_path, 1)
            risk = commits * cc
            risks.append(
                {
                    "file": file_path,
                    "commits": commits,
                    "complexity": cc,
                    "risk_score": round(risk, 1),
                }
            )

        risks.sort(key=lambda x: x["risk_score"], reverse=True)
        return risks[:20]

    def author_stats(self) -> List[Dict[str, Any]]:
        """Kim ne kadar kod degistirmis?"""
        stats: Dict[str, dict[str, Any]] = defaultdict(
            lambda: {"commits": 0, "additions": 0, "deletions": 0, "files": set()}
        )

        for commit in self.repo.iter_commits(max_count=200):
            self._collect_author_stats(commit, stats)

        return [
            {
                "author": a,
                "commits": s["commits"],
                "additions": s["additions"],
                "deletions": s["deletions"],
                "files_touched": len(s["files"]),
            }
            for a, s in sorted(
                stats.items(), key=lambda x: x[1]["commits"], reverse=True
            )
        ]

    def _collect_author_stats(
        self, commit: Any, stats: Dict[str, dict[str, Any]]
    ) -> None:
        author = commit.author.name
        if author is None:
            return
        stats[author]["commits"] += 1
        if not commit.parents:
            return
        try:
            diff = commit.diff(commit.parents[0])
            for d in diff:
                self._process_author_diff(d, stats[author])
        except Exception as e:
            logger.debug(f"Author stats diff error: {e}", exc_info=True)

    def _process_author_diff(self, d: Any, author_stat: dict[str, Any]) -> None:
        if d.b_path:
            author_stat["files"].add(d.b_path)
        if not d.diff:
            return
        dt = (
            d.diff.decode("utf-8", errors="replace")
            if isinstance(d.diff, bytes)
            else d.diff
        )
        author_stat["additions"] += max(0, dt.count("\n+") - 1)
        author_stat["deletions"] += max(0, dt.count("\n-") - 1)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _find_function_file(
        self, func_name: str, hint: Optional[str] = None
    ) -> Optional[str]:
        """Fonksiyon adini dosyalarda ara."""
        if hint and (self.repo_root / hint).exists():
            return str(self.repo_root / hint)

        for py_file in self.repo_root.rglob("*.py"):
            if "__pycache__" in str(py_file):
                continue
            if self._file_contains_func(py_file, func_name):
                return str(py_file)
        return None

    def _file_contains_func(self, py_file: Path, func_name: str) -> bool:
        try:
            content = py_file.read_text(encoding="utf-8", errors="replace")
            return f"def {func_name}(" in content or f"class {func_name}" in content
        except Exception as e:
            logger.debug(f"File read error for '{py_file}': {e}", exc_info=True)
            return False

    def _find_function_lines(self, file_path: str, func_name: str) -> Tuple[int, int]:
        """Fonksiyonun satir araligini bul."""
        try:
            with open(file_path, encoding="utf-8", errors="replace") as f:
                lines = f.readlines()
        except Exception as e:
            logger.debug(f"File read error for '{file_path}': {e}", exc_info=True)
            return (1, 50)

        for i, line in enumerate(lines):
            if re.search(rf"\bdef\s+{re.escape(func_name)}\s*\(", line):
                start = i + 1
                end = self._find_function_end_line(lines, i, line)
                return (start, end)
        return (1, 50)

    def _find_function_end_line(
        self, lines: List[str], start_idx: int, start_line: str
    ) -> int:
        base_indent = len(start_line) - len(start_line.lstrip())
        end = len(lines)
        for j in range(start_idx + 1, len(lines)):
            stripped = lines[j].rstrip()
            if not stripped or stripped.startswith(("#")):
                continue
            line_indent = len(lines[j]) - len(lines[j].lstrip())
            if line_indent <= base_indent:
                end = j
                break
        return end

    def _parse_hunks(self, diff_text: str) -> List[Tuple[int, int]]:
        """Diff'ten hunk bilgilerini cikar."""
        hunks = []
        for line in diff_text.split("\n"):
            if not line.startswith("@@"):
                continue
            m = re.search(r"\+(\d+)(?:,(\d+))?", line)
            if m:
                start = int(m.group(1))
                count = int(m.group(2)) if m.group(2) else 1
                hunks.append((start, count))
        return hunks

    @staticmethod
    def _overlaps(s1: int, e1: int, s2: int, e2: int) -> bool:
        return max(s1, s2) <= min(e1, e2)


# ------------------------------------------------------------------
# Faz A.2: Git Analytics — Churn & Author Experience
# ------------------------------------------------------------------


class GitAnalytics:
    """Git tabanli kod evrim metrikleri."""

    def __init__(self, repo_path: str = ".") -> None:
        import git

        self.repo = git.Repo(
            str(Path(repo_path).resolve()), search_parent_directories=True
        )
        self.repo_root = Path(self.repo.working_dir)

    def get_function_churn(self, function_name: str) -> Dict[str, Any]:
        """Fonksiyon bazinda degisim istatistigi."""
        try:
            file_path = self._find_file(function_name)
            if not file_path:
                return {
                    "change_count": 0,
                    "last_change_days": 999,
                    "is_stable": True,
                    "churn_rate": "low",
                }
            rel = str(Path(file_path).relative_to(self.repo_root))
            commits = list(self.repo.iter_commits(paths=rel, max_count=50))
            return self._calculate_churn_metrics(commits)
        except Exception as e:
            logger.debug(
                f"Function churn error for '{function_name}': {e}", exc_info=True
            )
            return {
                "change_count": 0,
                "last_change_days": 999,
                "is_stable": True,
                "churn_rate": "low",
            }

    def _calculate_churn_metrics(self, commits: List[Any]) -> Dict[str, Any]:
        change_count = len(commits)
        if not commits:
            return {
                "change_count": 0,
                "last_change_days": 999,
                "is_stable": True,
                "churn_rate": "low",
            }

        from datetime import datetime, timezone

        last = datetime.fromtimestamp(commits[0].committed_date, tz=timezone.utc)
        days = (datetime.now(timezone.utc) - last).days
        rate = "high" if change_count > 10 else "medium" if change_count > 3 else "low"
        return {
            "change_count": change_count,
            "last_change_days": days,
            "is_stable": days > 30,
            "churn_rate": rate,
        }

    def get_author_experience(self, file_path: str) -> Dict[str, Any]:
        """Dosyanin yazar deneyim seviyesi."""
        try:
            rel = str(Path(file_path).relative_to(self.repo_root))
            commits = list(self.repo.iter_commits(paths=rel, max_count=50))
            if not commits:
                return {
                    "primary_author": "unknown",
                    "author_commits": 0,
                    "experience_level": "junior",
                }
            from collections import Counter

            authors = Counter(c.author.name for c in commits)
            primary = authors.most_common(1)[0][0]
            total = sum(authors.values())
            level = "senior" if total > 100 else "mid" if total > 20 else "junior"
            return {
                "primary_author": primary,
                "total_commits": total,
                "experience_level": level,
            }
        except Exception as e:
            logger.debug(
                f"Author experience error for '{file_path}': {e}", exc_info=True
            )
            return {
                "primary_author": "unknown",
                "total_commits": 0,
                "experience_level": "junior",
            }

    def _find_file(self, func_name: str) -> Optional[str]:
        for py_file in self.repo_root.rglob("*.py"):
            if "__pycache__" in str(py_file):
                continue
            if self._check_file_for_func(py_file, func_name):
                return str(py_file)
        return None

    def _check_file_for_func(self, py_file: Path, func_name: str) -> bool:
        try:
            return f"def {func_name}(" in py_file.read_text(
                encoding="utf-8", errors="replace"
            )
        except Exception as e:
            logger.debug(f"File search error for '{func_name}': {e}", exc_info=True)
            return False

    # ------------------------------------------------------------------
    # Line-level churn & hotspot
    # ------------------------------------------------------------------

    def get_line_blame(self, file_path: str, function_name: str = "") -> Dict[str, Any]:
        """Satir bazinda blame analizi — her satiri kim, ne zaman degistirdi?"""
        try:
            rel = str(Path(file_path).relative_to(self.repo_root))
            blame_data = self.repo.git.blame(rel, "--line-porcelain", "--")
            line_authors = self._parse_porcelain_blame(blame_data)

            return {
                "file": file_path,
                "total_lines": len(line_authors),
                "unique_authors": len(set(a["author"] for a in line_authors.values())),
                "avg_age_days": round(
                    sum(a["days_ago"] for a in line_authors.values())
                    / max(len(line_authors), 1)
                ),
                "line_details": line_authors,
            }
        except Exception as e:
            logger.warning(f"Git blame error for '{file_path}': {e}")
            return {"error": "Git blame not available", "total_lines": 0}

    def _parse_porcelain_blame(self, blame_data: str) -> dict[int, Dict[str, Any]]:
        line_authors: dict[int, Dict[str, Any]] = {}
        current_author = ""
        current_line = 0

        for line in blame_data.split("\n"):
            if line.startswith("author "):
                current_author = line[7:].strip()
            elif line.startswith("author-time "):
                self._record_line_time(line, current_author, current_line, line_authors)
            elif line and line[0].isdigit():
                current_line = int(line.split()[0])
        return line_authors

    def _record_line_time(
        self, line: str, author: str, line_num: int, target_dict: dict
    ) -> None:
        if line_num <= 0:
            return
        from datetime import datetime, timezone

        ts = int(line[12:].strip())
        dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        target_dict[line_num] = {
            "author": author,
            "date": dt.isoformat(),
            "days_ago": (datetime.now(timezone.utc) - dt).days,
        }

    def get_line_age_distribution(self, file_path: str) -> Dict[str, Any]:
        """Dosyadaki satirlarin yas dagilimi (0-30, 30-90, 90-180, 180+ gun)."""
        blame = self.get_line_blame(file_path)
        if "error" in blame:
            return blame

        dist = {
            "new (<30d)": 0,
            "recent (30-90d)": 0,
            "old (90-180d)": 0,
            "ancient (180+)": 0,
        }
        for ld in blame.get("line_details", {}).values():
            days = ld["days_ago"]
            self._increment_distribution(dist, days)
        return {"file": file_path, "distribution": dist}

    def _increment_distribution(self, dist: dict, days: int) -> None:
        if days < 30:
            dist["new (<30d)"] += 1
        elif days < 90:
            dist["recent (30-90d)"] += 1
        elif days < 180:
            dist["old (90-180d)"] += 1
        else:
            dist["ancient (180+)"] += 1

    def get_hotspot_rankings(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """Churn × complexity hotspot siralamasi — en riskli fonksiyonlar."""
        import json
        from pathlib import Path as P

        meta_path = P(self.repo_root) / "data" / "code_metadata.json"
        try:
            with open(meta_path) as f:
                metadata = json.load(f)
        except Exception as e:
            logger.warning(f"Hotspot metadata read error: {e}")
            return []

        results = []
        seen = set()
        for ch in metadata:
            self._process_hotspot_entry(ch, seen, results)

        results.sort(key=lambda x: x["hotspot_score"], reverse=True)
        return results[:top_n]

    def _process_hotspot_entry(self, ch: dict, seen: set, results: list) -> None:
        fn = ch.get("function_name", "")
        if not fn or fn.startswith("_") or fn in seen:
            return
        seen.add(fn)
        churn_data = self.get_function_churn(fn)
        cc = ch.get("complexity", 1)
        change_count = churn_data.get("change_count", 0)
        days = max(churn_data.get("last_change_days", 365), 1)
        recency_factor = min(365.0 / days, 10.0)
        hotspot = round(cc * (1 + change_count) * recency_factor * 0.5, 1)
        results.append(
            {
                "function": fn,
                "file": ch.get("file", ""),
                "complexity": cc,
                "change_count": change_count,
                "last_change_days": days,
                "hotspot_score": hotspot,
                "risk": (
                    "critical"
                    if hotspot > 100
                    else "high" if hotspot > 50 else "medium" if hotspot > 20 else "low"
                ),
            }
        )

    def get_refactor_priority(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """Refaktor onceliklendirme: yuksek churn + yuksek complexity + cok yazar."""
        hotspots = self.get_hotspot_rankings(top_n * 3)
        for h in hotspots:
            self._enrich_refactor_priority(h)

        hotspots.sort(key=lambda x: x.get("priority_score", 0), reverse=True)
        return hotspots[:top_n]

    def _enrich_refactor_priority(self, h: dict) -> None:
        try:
            blame = self.get_line_blame(h["file"], h["function"])
            h["unique_authors"] = blame.get("unique_authors", 0)
            h["avg_age_days"] = blame.get("avg_age_days", 0)
            instability = (
                1.0 if h["change_count"] > 10 else 0.5 if h["change_count"] > 3 else 0.2
            )
            h["priority_score"] = round(
                h["hotspot_score"] * h["unique_authors"] * instability * 0.1, 1
            )
        except Exception as e:
            logger.debug(f"Refactor priority error: {e}", exc_info=True)
            h["priority_score"] = h["hotspot_score"]

    def get_coupled_churn(self, function_name: str) -> Dict[str, Any]:
        """Bir fonksiyonla birlikte degisen diger fonksiyonlar (co-change analysis)."""
        try:
            file_path = self._find_file(function_name)
            if not file_path:
                return {"error": f"'{function_name}' bulunamadi"}

            rel = str(Path(file_path).relative_to(self.repo_root))
            commits = list(self.repo.iter_commits(paths=rel, max_count=20))
            coupled_files: Dict[str, Any] = {}
            for commit in commits:
                self._collect_coupled_files(commit, rel, coupled_files)

            return {
                "function": function_name,
                "file": rel,
                "co_changed_files": len(coupled_files),
                "top_coupled": sorted(coupled_files.items(), key=lambda x: -x[1])[:5],
            }
        except Exception as e:
            logger.warning(f"Co-change analysis error for '{function_name}': {e}")
            return {"error": "Git co-change analysis not available"}

    def _collect_coupled_files(
        self, commit: Any, rel_path: str, coupled_files: Dict[str, int]
    ) -> None:
        parent = commit.parents[0] if commit.parents else None
        for diff_item in commit.diff(parent):
            if not diff_item.a_path:
                continue
            other = diff_item.a_path
            if other != rel_path and other.endswith(".py"):
                coupled_files[other] = coupled_files.get(other, 0) + 1
