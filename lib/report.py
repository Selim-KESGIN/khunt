#!/usr/bin/env python3
"""
Comprehensive Project Report Generator.
Tek komutla tum analizleri birlestiren kapsamli rapor.

Cikti formatlari:
  - Markdown (varsayilan)
  - JSON (CI/API icin)
  - HTML (goruntuleme icin)

Bilesenler:
  1. Executive Summary
  2. Architecture Diagram
  3. Code Health Score
  4. Bug Report
  5. Complexity Analysis
  6. Design Patterns
  7. Git Activity
  8. Top Risks & Recommendations

Kullanim:
  python report.py                     # Markdown ciktisi
  python report.py --format json       # JSON ciktisi
  python report.py --output report.md  # Dosyaya kaydet
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Kapsamli proje raporu olusturucu.

    Tum analiz modullerini sirayla cagirir,
    sonuclari birlestirir, formatlanmis rapor uretir.
    """

    META_PATH = "./data/code_metadata.json"

    def __init__(self, meta_path: Optional[str] = None) -> None:
        """
        ReportGenerator nesnesini baslatir.

        Args:
            meta_path: Analiz edilecek metadata dosyasinin yolu.
        """
        self.meta_path: str = meta_path or self.META_PATH
        self._cache: Dict[str, Any] = {}
        self._last_mtime: float = 0.0

    # ------------------------------------------------------------------
    # Data Collection
    # ------------------------------------------------------------------

    def _is_cache_valid(self) -> bool:
        """Cache durumunun gecerli olup olmadigini kontrol eder."""
        if not self._cache:
            return False
        try:
            current_mtime = Path(self.meta_path).stat().st_mtime
            # Yol degisti mi veya dosya modifikasyon zamani guncellendi mi?
            if (
                self._cache.get("meta_path") != self.meta_path
                or self._last_mtime != current_mtime
            ):
                return False
            return True
        except Exception as e:
            logger.debug(f"Cache validity check failed: {e}")
            return False

    def collect(self) -> Dict[str, Any]:
        """
        Tum analiz verilerini senkron olarak toplayip birlestirir.

        Returns:
            Dict[str, Any]: Rapor verilerini iceren sozluk.
        """
        if self._is_cache_valid():
            return self._cache

        try:
            self._last_mtime = Path(self.meta_path).stat().st_mtime
        except Exception as e:
            logger.debug(f"Metadata mtime read failed: {e}")
            self._last_mtime = 0.0

        data: Dict[str, Any] = {
            "generated_at": datetime.now().isoformat(),
            "meta_path": self.meta_path,
        }

        # 1. Stats
        data["stats"] = self._safe_call("_collect_stats")

        # 2. Architecture
        data["architecture"] = self._safe_call("_collect_arch")

        # 3. Health
        data["health"] = self._safe_call("_collect_health")

        # 4. Bugs
        data["bugs"] = self._safe_call("_collect_bugs")

        # 5. Patterns
        data["patterns"] = self._safe_call("_collect_patterns")

        # 6. Git
        data["git"] = self._safe_call("_collect_git")

        # 7. Hotspots
        data["hotspots"] = self._safe_call("_collect_hotspots")

        self._cache = data
        return data

    async def collect_async(self) -> Dict[str, Any]:
        """
        Tum analiz verilerini asenkron olarak toplayip birlestirir.

        Returns:
            Dict[str, Any]: Rapor verilerini iceren sozluk.
        """
        if self._is_cache_valid():
            return self._cache

        try:
            self._last_mtime = Path(self.meta_path).stat().st_mtime
        except Exception as e:
            logger.debug(f"Metadata mtime read failed (async): {e}")
            self._last_mtime = 0.0

        data: Dict[str, Any] = {
            "generated_at": datetime.now().isoformat(),
            "meta_path": self.meta_path,
        }

        # Stats asenkron olarak toplanir
        data["stats"] = await self._collect_stats_async()

        # Digerleri senkron cagirilir (CPU-bound)
        data["architecture"] = self._safe_call("_collect_arch")
        data["health"] = self._safe_call("_collect_health")
        data["bugs"] = self._safe_call("_collect_bugs")
        data["patterns"] = self._safe_call("_collect_patterns")
        data["git"] = self._safe_call("_collect_git")
        data["hotspots"] = self._safe_call("_collect_hotspots")

        self._cache = data
        return data

    # ------------------------------------------------------------------
    # Sub-collectors
    # ------------------------------------------------------------------

    def _safe_call(self, method: str) -> Dict[str, Any]:
        try:
            return getattr(self, method)()  # type: ignore[no-any-return]
        except Exception as e:
            logger.debug(f"Safe call {method} failed: {e}")
            return {"error": str(e)[:200]}

    def _collect_stats(self) -> Dict[str, Any]:
        """Senkron olarak metadata istatistiklerini hesaplar."""
        try:
            with open(self.meta_path) as f:
                chunks = json.load(f)
        except Exception as e:
            logger.debug(f"Stats load failed: {e}")
            return {"files": 0, "functions": 0, "chunks": 0}

        return self._process_chunks(chunks)

    async def _collect_stats_async(self) -> Dict[str, Any]:
        """Asenkron olarak metadata istatistiklerini aiofiles ile okuyup hesaplar."""
        import aiofiles

        try:
            async with aiofiles.open(self.meta_path, mode="r") as f:
                content = await f.read()
                chunks = json.loads(content)
        except Exception as e:
            logger.debug(f"Async stats load failed: {e}")
            return {"files": 0, "functions": 0, "chunks": 0}

        return self._process_chunks(chunks)

    def _process_chunks(self, chunks: list[Dict[str, Any]]) -> Dict[str, Any]:
        """Chunk listesinden metrikleri hesaplar."""
        files = len(set(c.get("file", "") for c in chunks))
        funcs = len(
            set(c.get("function_name", "") for c in chunks if c.get("function_name"))
        )
        cls = len(set(c.get("class_name", "") for c in chunks if c.get("class_name")))
        total_lines = sum(c.get("end_line", 0) - c.get("start_line", 0) for c in chunks)
        total_cc = sum(c.get("complexity", 0) for c in chunks)

        return {
            "files": files,
            "functions": funcs,
            "classes": cls,
            "chunks": len(chunks),
            "total_lines": total_lines,
            "total_complexity": total_cc,
            "avg_complexity": round(total_cc / max(funcs, 1), 1),
        }

    def _collect_arch(self) -> Dict[str, Any]:
        from architect import ArchitectureAnalyzer

        aa = ArchitectureAnalyzer()
        aa.load(self.meta_path)
        return {
            "type": aa.detect_architecture(),
            "layers": aa.layer_summary(),
            "diagram": aa.diagram(),
        }

    def _collect_health(self) -> Dict[str, Any]:
        from dashboard import HealthDashboard

        dash = HealthDashboard(self.meta_path)
        dash.load()
        return dash.compute_score()

    def _collect_bugs(self) -> Dict[str, Any]:
        from bug_scanner import BugScanner

        bs = BugScanner()
        bs.load(self.meta_path)
        return bs.summary()

    def _collect_patterns(self) -> Dict[str, Any]:
        from patterns import PatternDetector

        pd = PatternDetector()
        pd.load(self.meta_path)
        results = pd.detect()
        return {
            "design": [r for r in results if "⚠" not in r.get("pattern", "")],
            "anti": [r for r in results if "⚠" in r.get("pattern", "")],
        }

    def _collect_git(self) -> Dict[str, Any]:
        try:
            from git_intel import GitIntel

            gi = GitIntel()
            return {
                "churn": gi.churn(5),
                "authors": gi.author_stats()[:5],
            }
        except Exception as e:
            logger.debug(f"Git collection failed: {e}")
            return {"note": "git not available"}

    def _collect_hotspots(self) -> Dict[str, Any]:
        from insights import Insights

        ins = Insights()
        ins.load(self.meta_path)
        return {
            "functions": ins.hotspots(5),
            "files": ins.file_hotspots(5),
        }

    # ------------------------------------------------------------------
    # Markdown Report
    # ------------------------------------------------------------------

    def render_markdown(self) -> str:
        data = self.collect()
        s = data.get("stats", {})
        a = data.get("architecture", {})
        h = data.get("health", {})
        b = data.get("bugs", {})
        p = data.get("patterns", {})
        g = data.get("git", {})

        lines = [
            "# Code-RAG Pro — Project Analysis Report",
            f"**Generated:** {data['generated_at'][:19]}",
            f"**Files:** {s.get('files', 0)} | "
            f"**Functions:** {s.get('functions', 0)} | "
            f"**Classes:** {s.get('classes', 0)}",
            "",
            "---",
            "",
            "## 1. Health Score",
            f"**Overall:** {h.get('overall_score', '?')}/100 ({h.get('grade', '?')})",
            f"**Code Quality:** {h.get('components', {}).get('code_quality', '?')}/100",
            f"**Bugs:** {h.get('components', {}).get('bug_count', 0)}",
            f"**Anti-Patterns:** {h.get('components', {}).get('anti_patterns', 0)}",
            "",
            "## 2. Architecture",
            f"**Type:** {a.get('type', '?')}",
            "```",
            a.get("diagram", "N/A"),
            "```",
            "",
            "## 3. Bugs & Vulnerabilities",
        ]

        if b:
            lines.append(
                f"**Total:** {b.get('total_bugs', 0)} "
                f"(Risk: {b.get('assessment', '?')}, Score: {b.get('risk_score', 0)})"
            )
            lines.append("")
            lines.append("| Severity | Count |")
            lines.append("|----------|-------|")
            for sev, cnt in b.get("by_severity", {}).items():
                lines.append(f"| {sev} | {cnt} |")
            lines.append("")
            for bug in b.get("top_bugs", [])[:8]:
                lines.append(f"- **[{bug.get('cwe', '?')}]** {bug.get('message', '?')}")
                lines.append(f"  → {bug.get('fix', '?')}")

        lines.extend(
            [
                "",
                "## 4. Complexity",
                f"**Average:** {s.get('avg_complexity', '?')} | "
                f"**Total:** {s.get('total_complexity', 0)}",
                "",
                "### 🔥 Top Hotspots",
            ]
        )
        for hf in data.get("hotspots", {}).get("functions", [])[:5]:
            lines.append(
                f"- **{hf.get('function_name', '?')}()** — "
                f"CC:{hf.get('complexity', 0)}, "
                f"called by {hf.get('caller_count', 0)}, "
                f"score: {hf.get('hotspot_score', 0)}"
            )

        lines.extend(
            [
                "",
                "## 5. Design Patterns",
            ]
        )
        dp = p.get("design", [])
        if dp:
            pattern_counts: Dict[str, Any] = {}
            for r in dp:
                name = r.get("pattern", "?")
                pattern_counts[name] = pattern_counts.get(name, 0) + 1
            for name, count in pattern_counts.items():
                lines.append(f"- **{name}**: {count}")
        else:
            lines.append("No design patterns detected.")

        ap = p.get("anti", [])
        if ap:
            lines.extend(["", "### ⚠️ Anti-Patterns"])
            for r in ap:
                lines.append(
                    f"- **{r.get('pattern', '?')}** @ {r.get('location', '?')}"
                )
                lines.append(f"  {r.get('evidence', '')}")

        lines.extend(
            [
                "",
                "## 6. Git Activity",
            ]
        )
        if g.get("churn"):
            lines.append("### Top Churning Files")
            for c in g["churn"][:5]:
                lines.append(f"- {c['file']} ({c['commits']} commits)")

        lines.extend(
            [
                "",
                "---",
                "*Report generated by Code-RAG Pro v8*",
            ]
        )
        return "\n".join(lines)

    def render_html(self) -> str:
        """Render report as HTML."""
        """Basit HTML rapor."""
        md = self.render_markdown()
        return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<title>Code-RAG Pro Report</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 900px; margin: auto; padding: 20px; }}
  h1 {{ color: #2c3e50; }} h2 {{ color: #34495e; border-bottom: 2px solid #eee; }}
  table {{ border-collapse: collapse; }} td, th {{ padding: 6px 12px; border: 1px solid #ddd; }}
  pre {{ background: #f5f5f5; padding: 12px; border-radius: 6px; overflow-x: auto; }}
</style></head><body>
{self._md_to_html(md)}
</body></html>"""

    @staticmethod
    def _md_to_html(md: str) -> str:
        """Temel Markdown → HTML donusumu."""
        import re

        # Headers
        md = re.sub(r"^#### (.+)$", r"<h4>\1</h4>", md, flags=re.M)
        md = re.sub(r"^### (.+)$", r"<h3>\1</h3>", md, flags=re.M)
        md = re.sub(r"^## (.+)$", r"<h2>\1</h2>", md, flags=re.M)
        md = re.sub(r"^# (.+)$", r"<h1>\1</h1>", md, flags=re.M)
        # Bold
        md = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", md)
        # Code blocks
        md = re.sub(r"```(.*?)```", r"<pre>\1</pre>", md, flags=re.DOTALL)
        # Inline code
        md = re.sub(r"`([^`]+)`", r"<code>\1</code>", md)
        # Lists
        md = re.sub(r"^- (.+)$", r"<li>\1</li>", md, flags=re.M)
        # Tables
        md = re.sub(
            r"^\|(.+)\|$",
            r"<tr><td>" + r"</td><td>".join(r"\1".split("|")) + r"</td></tr>",
            md,
            flags=re.M,
        )
        md = "<table>" + md + "</table>" if "|" in md else md
        # Paragraphs
        paragraphs = md.split("\n\n")
        result = []
        for p in paragraphs:
            p = p.strip()
            if p and not p.startswith("<"):
                result.append(f"<p>{p}</p>")
            else:
                result.append(p)
        return "\n".join(result)

    def save(self, path: str, fmt: str = "md") -> str:
        """Raporu dosyaya kaydet."""
        if fmt == "json":
            content = json.dumps(
                self.collect(), indent=2, ensure_ascii=False, default=str
            )
        elif fmt == "html":
            content = self.render_html()
        else:
            content = self.render_markdown()
        Path(path).write_text(content, encoding="utf-8")
        logger.info(f"Report saved: {path} ({len(content)} chars)")
        return path


def main() -> None:
    import argparse

    p = argparse.ArgumentParser(description="Code-RAG Pro Report Generator")
    p.add_argument("--format", "-f", choices=["md", "json", "html"], default="md")
    p.add_argument("--output", "-o", default=None)
    p.add_argument("--meta", default=None, help="Metadata path")
    args = p.parse_args()

    logging.basicConfig(level=logging.WARNING)

    rg = ReportGenerator(args.meta)
    fmt = args.format

    if args.output:
        rg.save(args.output, fmt)
        print(f"Report saved: {args.output}")
    else:
        if fmt == "json":
            print(json.dumps(rg.collect(), indent=2, ensure_ascii=False, default=str))
        elif fmt == "html":
            print(rg.render_html())
        else:
            print(rg.render_markdown())


if __name__ == "__main__":
    main()
