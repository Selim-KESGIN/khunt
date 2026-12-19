"""
Proactive Intelligence Advisor — Gunluk kod tabani brifingi.
Tum analiz modullerini birlestirir, aksiyon alinabilir rapor uretir.

Rapor bolumleri:
  - Executive Summary (tek cumle)
  - Health Score + Trend
  - Critical Issues (error-level bugs, high risks)
  - Hotspots (top 3 risky areas)
  - Recommendations (sirali aksiyon listesi)
  - Positive Highlights

Kullanim:
    advisor = ProactiveAdvisor()
    advisor.load("./data/code_metadata.json")
    report = advisor.briefing()
    print(report)
"""

import json
import logging
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


class ProactiveAdvisor:
    """Proaktif kod tabani danismani.

    Sabah brifingi gibi: "Iste bugun bilmeniz gerekenler."
    """

    def __init__(self) -> None:
        self._meta_path = "./data/code_metadata.json"
        self._loaded = False

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        """Load advisor data from metadata."""
        self._meta_path = meta_path
        try:
            with open(meta_path) as f:
                json.load(f)
            self._loaded = True
            return True
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False

    # ------------------------------------------------------------------
    # Data Collection
    # ------------------------------------------------------------------

    def _collect_all(self) -> Dict[str, Any]:
        """Tum analiz modullerinden veri topla."""
        data = {
            "bugs": self._safe_import("bug_scanner", "BugScanner"),
            "review": self._safe_import("reviewer", "CodeReviewer"),
            "insights": self._safe_import("insights", "Insights"),
            "patterns": self._safe_import("patterns", "PatternDetector"),
            "impact": self._safe_import("impact", "ImpactAnalyzer"),
            "xref": self._safe_import("xref", "CrossReference"),
        }

        results = {}
        for key, mod_cls in data.items():
            if mod_cls is None:
                continue
            try:
                instance = mod_cls()
                instance.load(self._meta_path)
                results[key] = self._collect_result(key, instance)
            except Exception as e:
                logger.debug(f"Non-critical error collecting {key}: {e}", exc_info=True)
                results[key] = {"error": str(e)}

        return results

    def _collect_result(self, key: str, instance: Any) -> Any:
        """Modul tipine gore dogru metodu cagir."""
        handlers = {
            "bugs": lambda i: i.summary(),
            "review": lambda i: i.review_all(),
            "insights": lambda i: i.summary(),
            "patterns": lambda i: self._collect_patterns(i),
            "impact": lambda i: i.most_impactful(5),
            "xref": lambda i: {"stats": i.stats},
        }
        handler = handlers.get(key)
        if handler:
            return handler(instance)  # type: ignore[no-untyped-call]
        return {}

    @staticmethod
    def _collect_patterns(instance: Any) -> Dict[str, List[str]]:
        r = instance.detect()
        return {
            "design": [x for x in r if "\u26a0" not in x.get("pattern", "")],
            "anti": [x for x in r if "\u26a0" in x.get("pattern", "")],
        }

    def _safe_import(self, module: str, cls: str) -> Any:
        try:
            mod = __import__(module)
            return getattr(mod, cls)
        except Exception:
            logger.debug(f"Safe import failed for {module}.{cls}", exc_info=True)
            return None

    # ------------------------------------------------------------------
    # Briefing
    # ------------------------------------------------------------------

    def briefing(self) -> str:
        """Tam brifing raporu."""
        if not self._loaded:
            return "Metadata yuklu degil."

        data = self._collect_all()

        lines = []
        lines.append("╔══════════════════════════════════════════════════════════════╗")
        lines.append(
            "║         📋 CODE-RAG PRO — DAILY BRIEFING                      ║"
        )
        lines.append("╚══════════════════════════════════════════════════════════════╝")

        # Executive Summary
        bugs = data.get("bugs", {})
        review = data.get("review", {})
        patterns = data.get("patterns", {})
        data.get("insights", {})
        impact = data.get("impact", [])

        # Health Score
        bug_count = bugs.get("total_bugs", 0)
        bugs.get("assessment", "low")
        avg_score = review.get("avg_func_score", 100)
        anti_count = len(patterns.get("anti", []))

        health = (
            "EXCELLENT"
            if avg_score >= 95 and bug_count < 3
            else (
                "GOOD"
                if avg_score >= 85
                else "NEEDS ATTENTION" if avg_score >= 70 else "CRITICAL"
            )
        )

        lines.append(
            f"  🩺  Health: {health} | Score: {avg_score}/100 | Bugs: {bug_count}"
        )

        # Critical Issues
        critical = []
        sev = bugs.get("by_severity", {})
        if bug_count > 0:
            if sev.get("error", 0) > 0:
                critical.append(f"🔴 {sev['error']} critical bugs (CWE violations)")
        if anti_count > 0:
            critical.append(f"🟡 {anti_count} anti-patterns detected")
        if avg_score < 85:
            critical.append("📉 Code quality below 85% — review needed")

        # Hotspots
        if impact:
            lines.append("  🔥  HOTSPOTS:")
            for i, imp in enumerate(impact[:3]):
                br = imp.get("blast_radius", "?")
                lines.append(
                    f"     [{i+1}] {imp.get('function', '?')}() — blast radius: {br}"
                )

        if critical:
            lines.append("  ⚠️  CRITICAL ISSUES:")
            for c in critical:
                lines.append(f"     {c}")

        # Design Patterns
        if patterns:
            dp = patterns.get("design", [])
            if dp:
                lines.append(f"  🎨 Design Patterns: {len(dp)} detected")
                pattern_types = set(p.get("pattern", "?") for p in dp)
                for pt in sorted(pattern_types):
                    count = sum(1 for p in dp if p.get("pattern") == pt)
                    lines.append(f"     • {pt}: {count}")

        # Recommendations (sirali)
        rec_num = 1
        if avg_score < 90:
            lines.append("  📝  RECOMMENDATIONS:")
            lines.append(
                f"     {rec_num}. Improve low-scoring functions (run: review all)"
            )
            rec_num += 1

        return "\n".join(lines)

    def quick_scan(self) -> Dict[str, Any]:
        """Hizli JSON ozet (CI icin)."""
        data = self._collect_all()
        bugs = data.get("bugs", {})
        review = data.get("review", {})
        patterns = data.get("patterns", {})

        return {
            "health_score": review.get("avg_func_score", 100),
            "bugs": bugs.get("total_bugs", 0),
            "bug_risk": bugs.get("assessment", "low"),
            "design_patterns": len(patterns.get("design", [])),
            "anti_patterns": len(patterns.get("anti", [])),
            "functions_analyzed": review.get("total_functions", 0),
            "critical_issues": (
                bugs.get("by_severity", {}).get("error", 0)
                + len(patterns.get("anti", []))
            ),
        }
