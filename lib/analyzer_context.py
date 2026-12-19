"""
Cross-Analyzer Context Pipeline — Faz 2.1.
Tum analizorleri tek bir cati altinda birlestirir.

Her fonksiyon icin zengin context:
  - Bug taramasi (BugScanner)
  - Kod incelemesi (CodeReviewer)
  - Risk tahmini (RiskPredictor)
  - Git analizi (GitAnalytics)
  - Test coverage (TestCoverage)
  - Cross-reference (CrossReference)
  - Hotspot skoru (Insights)
  - Complexity trendi (TrendAnalyzer)

Kullanim:
    ctx = AnalyzerContext()
    ctx.load()
    result = ctx.analyze("generate")
    print(ctx.combined_risk_score("generate"))
"""

import json
import logging
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


def _worker_analyze_function(
    meta_path: str, project_path: str, skip: List[str], func_name: str
) -> Dict[str, Any]:
    """Calisan surec gorevi: tek fonksiyonu 5 analizorle tarar.

    Metadata calisan surec tarafindan diskten okunur (worker basina 1 kere).
    Module seviyesinde tanimli olmasi ProcessPoolExecutor tarafindan pickle
    edilebilmesi icindir (bound method/obje yerine saf argumanlar gecilir).
    """
    ctx = AnalyzerContext(meta_path=meta_path, skip=skip, project_path=project_path)
    if not ctx.load():
        return {"function": func_name, "error": "metadata yuklenemedi"}
    return ctx.analyze(func_name)


@dataclass
class AnalyzerResult:
    """Tek bir analizorun sonucu."""

    analyzer: str
    score: float  # 0-1 arasi (1 = kotu/problemli)
    details: Dict[str, Any] = field(default_factory=dict)
    recommendations: List[str] = field(default_factory=list)


class AnalyzerContext:
    """Tum analizorleri birlestirir, zenginlestirilmis baglam ve risk skoru uretir.

    Agirliklar:
      - Bug scanner: 0.30 (guvenlik kritik)
      - Reviewer:    0.25 (kod kalitesi)
      - Predictor:   0.20 (risk tahmini)
      - Git intel:   0.15 (degisim sikligi)
      - Test coverage: 0.10 (test eksikligi)
    """

    WEIGHTS = {
        "bug_scanner": 0.30,
        "reviewer": 0.25,
        "predictor": 0.20,
        "git_intel": 0.15,
        "test_coverage": 0.10,
    }

    def __init__(
        self,
        meta_path: str = "./data/code_metadata.json",
        skip: Optional[List[str]] = None,
        project_path: str = ".",
    ) -> None:
        self.meta_path = meta_path
        self.project_path = (
            project_path  # git_intel: repo HEDEF projede aranir (CWD degil)
        )
        self._loaded = False
        self._metadata: List[Dict[str, Any]] = []
        self._skip = self._validate_skip(skip or [])

    @staticmethod
    def _validate_skip(skip: List[str]) -> set:
        """Atlanacak analizor adlari; bilinmeyen adlar uyarilarak yoksayilir."""
        bilinmeyen = [s for s in skip if s not in AnalyzerContext.WEIGHTS]
        for s in bilinmeyen:
            logger.warning(
                f"skip: bilinmeyen analizor '{s}' (gecerli: {', '.join(AnalyzerContext.WEIGHTS)})"
            )
        return {s for s in skip if s in AnalyzerContext.WEIGHTS}

    def load(self) -> bool:
        try:
            with open(self.meta_path, "r", encoding="utf-8") as f:
                self._metadata = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False
        self._loaded = True
        return True

    def _find_chunk(self, func_name: str) -> Optional[Dict[str, Any]]:
        for ch in self._metadata:
            if ch.get("function_name") == func_name:
                return ch
        return None

    # ------------------------------------------------------------------
    # Individual Analyzers
    # ------------------------------------------------------------------

    def _run_bug_scanner(self, func_name: str) -> AnalyzerResult:
        try:
            from bug_scanner import BugScanner

            bs = BugScanner()
            bs._chunks = self._metadata
            bs._loaded = True
            bugs = bs.scan_function(func_name)
            error_count = sum(1 for b in bugs if b.get("severity") == "error")
            warning_count = sum(1 for b in bugs if b.get("severity") == "warning")
            total = len(bugs)
            score = min(1.0, (error_count * 0.3 + warning_count * 0.1))
            return AnalyzerResult(
                analyzer="bug_scanner",
                score=round(score, 3),
                details={
                    "total_bugs": total,
                    "errors": error_count,
                    "warnings": warning_count,
                    "bugs": bugs[:5],
                },
                recommendations=[b.get("fix", "") for b in bugs[:3] if b.get("fix")],
            )
        except Exception as e:
            logger.debug(f"Bug scanner failed: {e}")
            return AnalyzerResult("bug_scanner", 0.0)

    def _run_reviewer(self, func_name: str) -> AnalyzerResult:
        try:
            from reviewer import CodeReviewer

            rev = CodeReviewer()
            rev._chunks = self._metadata
            rev._loaded = True
            for ch in self._metadata:
                fn = ch.get("function_name", "")
                if fn:
                    rev._by_function.setdefault(fn, []).append(ch)
                fpath = ch.get("file", "")
                if fpath:
                    rev._by_file.setdefault(fpath, []).append(ch)
                for dep in ch.get("dependencies", []):
                    rev._callers.setdefault(dep, []).append(fn)

            result = rev.review_function(func_name)
            if "error" in result:
                return AnalyzerResult("reviewer", 0.0)
            score = max(0.0, min(1.0, (100 - result["score"]) / 100))
            return AnalyzerResult(
                analyzer="reviewer",
                score=round(score, 3),
                details={
                    "review_score": result["score"],
                    "complexity": result.get("complexity", 0),
                    "issue_count": result.get("issue_count", 0),
                    "top_issues": [
                        {"rule": i["rule"], "msg": i["message"]}
                        for i in result.get("issues", [])[:3]
                    ],
                },
                recommendations=result.get("suggestions", [])[:3],
            )
        except Exception as e:
            logger.debug(f"Reviewer failed: {e}")
            return AnalyzerResult("reviewer", 0.0)

    def _run_predictor(self, func_name: str) -> AnalyzerResult:
        try:
            from predictor import RiskPredictor

            rp = RiskPredictor()
            rp._chunks = self._metadata
            rp._loaded = True
            result = rp.predict_function(func_name)
            return AnalyzerResult(
                analyzer="predictor",
                score=round(result["risk_score"], 3),
                details={
                    "risk_level": result["risk_level"],
                    "critical_factors": result.get("critical_factors", []),
                    "recommendation": result.get("recommendation", ""),
                },
                recommendations=[result.get("recommendation", "")],
            )
        except Exception as e:
            logger.debug(f"Predictor failed: {e}")
            return AnalyzerResult("predictor", 0.0)

    def _run_git_intel(self, func_name: str) -> AnalyzerResult:
        try:
            from git_intel import GitAnalytics

            ga = GitAnalytics(self.project_path)
            churn = ga.get_function_churn(func_name)
            churn_score = {"high": 0.9, "medium": 0.5, "low": 0.1}.get(
                churn.get("churn_rate", "low"), 0.1
            )
            return AnalyzerResult(
                analyzer="git_intel",
                score=round(churn_score, 3),
                details={
                    "change_count": churn.get("change_count", 0),
                    "last_change_days": churn.get("last_change_days", 999),
                    "is_stable": churn.get("is_stable", True),
                    "churn_rate": churn.get("churn_rate", "low"),
                },
                recommendations=[
                    (
                        "High churn — consider stabilization"
                        if churn_score > 0.5
                        else "Stable code"
                    )
                ],
            )
        except Exception as e:
            logger.debug(f"Git intel failed: {e}", exc_info=True)
            return AnalyzerResult("git_intel", 0.0)

    def _run_test_coverage(self, func_name: str) -> AnalyzerResult:
        try:
            from testgen import TestCoverage

            tc = TestCoverage(self.meta_path)
            cov = tc.get_function_coverage(func_name)
            score = 1.0 - cov.get("coverage_ratio", 0.0)
            return AnalyzerResult(
                analyzer="test_coverage",
                score=round(score, 3),
                details={
                    "has_tests": cov.get("has_tests", False),
                    "test_count": cov.get("test_count", 0),
                    "coverage_ratio": cov.get("coverage_ratio", 0.0),
                },
                recommendations=[
                    (
                        "Add unit tests for this function"
                        if not cov.get("has_tests")
                        else "Test coverage adequate"
                    )
                ],
            )
        except Exception as e:
            logger.debug(f"Test coverage failed: {e}", exc_info=True)
            return AnalyzerResult("test_coverage", 0.0)

    # ------------------------------------------------------------------
    # Combined Analysis
    # ------------------------------------------------------------------

    def analyze(self, func_name: str) -> Dict[str, Any]:
        """Tek fonksiyon icin tum analizorleri calistir."""
        if not self._loaded:
            return {"error": "Metadata yuklu degil"}

        chunk = self._find_chunk(func_name)
        calistir: Dict[str, Any] = {
            "bug_scanner": self._run_bug_scanner,
            "reviewer": self._run_reviewer,
            "predictor": self._run_predictor,
            "git_intel": self._run_git_intel,
            "test_coverage": self._run_test_coverage,
        }
        results: Dict[str, AnalyzerResult] = {
            name: calistir[name](func_name)
            for name in calistir
            if name not in self._skip
        }

        combined = self._combined_risk(results)

        return {
            "function": func_name,
            "file": chunk.get("file", "?") if chunk else "?",
            "line": chunk.get("start_line", 0) if chunk else 0,
            "analyzers": {
                name: {
                    "score": r.score,
                    "details": r.details,
                    "recommendations": r.recommendations,
                }
                for name, r in results.items()
            },
            "combined_risk": combined["score"],
            "risk_level": combined["level"],
            "critical_findings": combined["critical"],
            "summary": combined["summary"],
        }

    def _combined_risk(self, results: Dict[str, AnalyzerResult]) -> Dict[str, Any]:
        """Agirlikli risk skoru hesapla.

        Skip'li calismada agirliklar aktif analizorler uzerine normalize edilir;
        skor her zaman 0-1 araliginda kalir (hepsi aktifken 1.0'a bolunur = eski davranis).
        """
        weighted = 0.0
        total_w = 0.0
        critical = []

        for name, result in results.items():
            weight = self.WEIGHTS.get(name, 0.0)
            weighted += result.score * weight
            total_w += weight

            if result.score > 0.7:
                critical.append(
                    {
                        "analyzer": name,
                        "score": result.score,
                        "details": result.details,
                    }
                )

        weighted = weighted / total_w if total_w > 0 else 0.0

        level = (
            "critical"
            if weighted > 0.7
            else "high" if weighted > 0.5 else "medium" if weighted > 0.3 else "low"
        )

        summary_parts = []
        if critical:
            summary_parts.append(f"{len(critical)} analyzer(s) report critical issues")
        if len(critical) >= 2:
            summary_parts.append("Multiple analyzers agree — high confidence alert")

        return {
            "score": round(weighted, 3),
            "level": level,
            "critical": critical,
            "summary": (
                "; ".join(summary_parts) if summary_parts else "No critical issues"
            ),
        }

    def analyze_all(
        self, top_n: int = 20, parallel: bool = True
    ) -> List[Dict[str, Any]]:
        """En riskli fonksiyonlari tara.

        parallel=True (varsayilan): her cekirdege 1 fonksiyon gorevi; bosalan
        cekirdege siradaki gorev dinamik atanir (ProcessPoolExecutor kuyrugu).
        parallel=False: eski seri davranis.
        """
        if not self._loaded:
            return []

        seen = set()
        funcs: List[str] = []
        for ch in self._metadata:
            fn = ch.get("function_name", "")
            if not fn or fn.startswith("_") or fn in seen:
                continue
            seen.add(fn)
            funcs.append(fn)

        results: List[Dict[str, Any]] = []
        if parallel and len(funcs) > 8:
            import os
            from concurrent.futures import ProcessPoolExecutor, as_completed

            workers = os.cpu_count() or 4
            with ProcessPoolExecutor(max_workers=workers) as pool:
                futures = {
                    pool.submit(
                        _worker_analyze_function,
                        self.meta_path,
                        self.project_path,
                        sorted(self._skip),
                        fn,
                    ): fn
                    for fn in funcs
                }
                for fut in as_completed(futures):
                    fn = futures[fut]
                    try:
                        r = fut.result()
                    except Exception as e:
                        logger.warning(f"Paralel analiz hatasi ({fn}): {e}")
                        continue
                    if isinstance(r, dict) and "error" not in r:
                        results.append(r)
        else:
            for fn in funcs:
                result = self.analyze(fn)
                if "error" not in result:
                    results.append(result)

        results.sort(key=lambda x: x["combined_risk"], reverse=True)
        return results[:top_n]

    def summary(self) -> Dict[str, Any]:
        """Proje geneli cross-analyzer ozet."""
        all_results = self.analyze_all(top_n=100)

        if not all_results:
            return {"error": "No functions to analyze"}

        scores = [r["combined_risk"] for r in all_results]
        levels: defaultdict[str, int] = defaultdict(int)
        for r in all_results:
            levels[r["risk_level"]] += 1

        return {
            "total_functions": len(all_results),
            "avg_combined_risk": round(sum(scores) / max(len(scores), 1), 3),
            "by_risk_level": dict(levels),
            "top_risks": all_results[:10],
            "critical_count": levels.get("critical", 0),
        }
