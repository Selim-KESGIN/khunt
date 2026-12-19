"""
Project Health Dashboard — Tum metrikleri tek ekranda.
Rich tabanli birlesik gosterge paneli.

Bilesenler:
  - Code Quality (reviewer scores)
  - Complexity (distribution chart)
  - Churn (git activity)
  - Bugs (bug scanner results)
  - Patterns (design + anti-patterns)
  - Coupling (dependency graph stats)
  - Risk matrix (churn × complexity)
  - Overall health score (0-100)

Kullanim:
    dash = HealthDashboard()
    dash.show()
    dash.export_json("health_report.json")
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


class HealthDashboard:
    """Proje saglik gostergesi.

    Tum analiz modullerini birlestirir:
      - reviewer, bug_scanner, patterns, depgraph, insights, git_intel
    Tek bir Rich dashboard'da gorsellestirir.
    """

    def __init__(self, meta_path: str = "./data/code_metadata.json") -> None:
        self.meta_path = meta_path
        self._meta: List[Dict[str, Any]] = []
        self._loaded = False

    def load(self) -> bool:
        try:
            with open(self.meta_path, "r", encoding="utf-8") as f:
                self._meta = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False
        self._loaded = True
        return True

    # ------------------------------------------------------------------
    # Data Collection
    # ------------------------------------------------------------------

    def _collect_review(self) -> Dict[str, Any]:
        try:
            from reviewer import CodeReviewer

            r = CodeReviewer()
            r.load(self.meta_path)
            return r.review_all()
        except Exception as e:
            logger.debug(f"_collect_review error: {e}", exc_info=True)
            return {"error": str(e), "avg_func_score": 100}

    def _collect_bugs(self) -> Dict[str, Any]:
        try:
            from bug_scanner import BugScanner

            bs = BugScanner()
            bs.load(self.meta_path)
            return bs.summary()
        except Exception as e:
            logger.debug(f"_collect_bugs error: {e}", exc_info=True)
            return {"error": str(e), "total_bugs": 0}

    def _collect_patterns(self) -> Dict[str, Any]:
        try:
            from patterns import PatternDetector

            pd = PatternDetector()
            pd.load(self.meta_path)
            results = pd.detect()
            dp = [r for r in results if "\u26a0" not in r.get("pattern", "")]
            ap = [r for r in results if "\u26a0" in r.get("pattern", "")]
            return {
                "design_patterns": len(dp),
                "anti_patterns": len(ap),
                "details": results,
            }
        except Exception as e:
            logger.debug(f"_collect_patterns error: {e}", exc_info=True)
            return {"error": str(e), "design_patterns": 0, "anti_patterns": 0}

    def _collect_git(self) -> Dict[str, Any]:
        try:
            from git_intel import GitIntel

            gi = GitIntel()
            churn = gi.churn(10)
            return {"top_churn": churn, "total_churn_files": len(gi.churn(100))}
        except Exception as e:
            logger.debug(f"_collect_git error: {e}", exc_info=True)
            return {
                "top_churn": [],
                "total_churn_files": 0,
                "note": "git not available",
            }

    def _classify_complexity(self, cc: int) -> str:
        """Karmasiklik skorunu siniflandir."""
        if cc <= 3:
            return "A (1-3)"
        if cc <= 7:
            return "B (4-7)"
        if cc <= 15:
            return "C (8-15)"
        return "D (16+)"

    def _collect_stats(self) -> Dict[str, Any]:
        files = len(set(ch.get("file", "") for ch in self._meta))
        funcs = len(
            set(
                ch.get("function_name", "")
                for ch in self._meta
                if ch.get("function_name")
            )
        )
        classes = len(
            set(ch.get("class_name", "") for ch in self._meta if ch.get("class_name"))
        )
        total_lines = sum(
            ch.get("end_line", 0) - ch.get("start_line", 0) for ch in self._meta
        )
        total_cc = sum(ch.get("complexity", 0) for ch in self._meta)
        avg_cc = round(total_cc / max(funcs, 1), 1)

        dist = {"A (1-3)": 0, "B (4-7)": 0, "C (8-15)": 0, "D (16+)": 0}
        for ch in self._meta:
            label = self._classify_complexity(ch.get("complexity", 0))
            dist[label] += 1

        return {
            "files": files,
            "functions": funcs,
            "classes": classes,
            "total_lines": total_lines,
            "total_complexity": total_cc,
            "avg_complexity": avg_cc,
            "complexity_distribution": dist,
        }

    # ------------------------------------------------------------------
    # Health Score
    # ------------------------------------------------------------------

    def compute_score(self) -> Dict[str, Any]:
        """0-100 arasi genel saglik skoru."""
        stats = self._collect_stats()
        review = self._collect_review()
        bugs = self._collect_bugs()
        patterns = self._collect_patterns()

        score = 100.0

        # Reviewer skoru (%40 agirlik)
        avg_func = review.get("avg_func_score", 100)
        score -= (100 - avg_func) * 0.4

        # Bug skoru (%30 agirlik)
        bug_risk = bugs.get("risk_score", 0)
        score -= min(bug_risk * 0.3, 30)

        # Complexity skew (%20 agirlik)
        avg_cc = stats.get("avg_complexity", 3)
        if avg_cc > 5:
            score -= min((avg_cc - 5) * 3, 20)

        # Anti-patterns (%10 agirlik)
        ap_count = patterns.get("anti_patterns", 0)
        score -= min(ap_count * 2, 10)

        score = max(0, min(100, round(score, 1)))

        grade = (
            "A+"
            if score >= 95
            else (
                "A"
                if score >= 85
                else (
                    "B"
                    if score >= 70
                    else "C" if score >= 55 else "D" if score >= 40 else "F"
                )
            )
        )

        return {
            "overall_score": score,
            "grade": grade,
            "components": {
                "code_quality": round(avg_func, 1),
                "bug_count": bugs.get("total_bugs", 0),
                "avg_complexity": avg_cc,
                "anti_patterns": ap_count,
            },
            "stats": stats,
            "review": review,
            "bugs": bugs,
            "patterns": patterns,
        }

    # ------------------------------------------------------------------
    # Rich Dashboard
    # ------------------------------------------------------------------

    def show(self) -> None:
        """Rich dashboard'u render et."""
        from rich.console import Console
        from rich.panel import Panel
        from rich.table import Table

        console = Console()
        hs = self.compute_score()

        # Baslik
        grade_color = (
            "green"
            if hs["grade"][0] in "AB"
            else "yellow" if hs["grade"][0] == "C" else "red"
        )
        console.print(
            Panel(
                f"[bold]Project Health: [{grade_color}]"
                f"{hs['overall_score']}/100 ({hs['grade']})"
                f"[/{grade_color}][/bold]",
                border_style=grade_color,
            )
        )

        # Metrik tablosu
        s = hs["stats"]
        c = hs["components"]
        table = Table(title="Key Metrics", show_header=False, box=None)
        table.add_column(style="dim")
        table.add_column()
        table.add_row("Files", str(s["files"]))
        table.add_row("Functions", str(s["functions"]))
        table.add_row("Classes", str(s["classes"]))
        table.add_row("Total Lines", str(s["total_lines"]))
        table.add_row("Avg Complexity", f"{c['avg_complexity']}")
        table.add_row("Code Quality", f"{c['code_quality']}/100")
        table.add_row("Bugs Found", str(c["bug_count"]))
        table.add_row("Anti-Patterns", str(c["anti_patterns"]))
        console.print(table)

        # Complexity dagilimi
        dist = s["complexity_distribution"]
        console.print("\n[bold]Complexity Distribution[/bold]")
        max_count = max(dist.values()) if dist.values() else 1
        for label, count in dist.items():
            bar = "█" * int(count / max(max_count, 1) * 25)
            console.print(f"  {label:12s} {bar} {count}")

        # Bug summary
        bugs = hs["bugs"]
        if bugs.get("by_severity"):
            console.print(f"\n[bold]Bugs: {bugs['total_bugs']} total[/bold]")
            for sev, count in bugs.get("by_severity", {}).items():
                icon = "🔴" if sev == "error" else "🟡" if sev == "warning" else "ℹ️"
                console.print(f"  {icon} {sev}: {count}")

        # Risk assessment
        console.print("\n[bold]Assessment:[/bold] ", end="")
        if hs["overall_score"] >= 85:
            console.print("[green]Production ready ✓[/green]")
        elif hs["overall_score"] >= 60:
            console.print(
                "[yellow]Needs attention — review highlighted issues[/yellow]"
            )
        else:
            console.print("[red]Critical — immediate action recommended[/red]")

    def export_json(self, path: str = "health_report.json") -> str:
        """JSON export."""
        hs = self.compute_score()
        hs["technical_debt"] = self.calculate_technical_debt()
        Path(path).write_text(json.dumps(hs, indent=2, ensure_ascii=False, default=str))
        return path

    def calculate_technical_debt(self) -> Dict[str, Any]:
        """Teknik borcu person-saat cinsinden hesapla (Faz 3.2)."""
        bugs = self._collect_bugs()
        stats = self._collect_stats()
        debt = {"critical": 0.0, "high": 0.0, "medium": 0.0, "low": 0.0}
        for b in bugs.get("top_bugs", []):
            sev = b.get("severity", "info")
            if sev == "error":
                debt["critical"] += 2.0
            elif sev == "warning":
                debt["high"] += 1.0
            else:
                debt["low"] += 0.5
        cc_d = stats.get("complexity_distribution", {}).get("D (16+)", 0)
        if stats.get("avg_complexity", 3) > 5:
            debt["high"] += cc_d * 1.5
        total = sum(debt.values())
        return {
            "hours": {k: round(v, 1) for k, v in debt.items()},
            "total_hours": round(total, 1),
            "total_days": round(total / 8, 1),
            "priority": (
                "✅ Dusuk" if total < 8 else "🟡 Orta" if total < 24 else "🔴 Yuksek"
            ),
        }
