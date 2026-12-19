"""
Predictive Bug Risk Analyzer — Faz B.1.
Bug olmadan once riskli bolgeleri tespit eder.

Risk Faktorleri (6 agirlikli):
  1. Churn (0.25) — bu kod ne siklikte degisiyor?
  2. Complexity (0.20) — cyclomatic complexity
  3. Test Coverage (0.20) — test var mi?
  4. Author Experience (0.10) — yazar kidemli mi?
  5. Dependencies (0.15) — kac bagimlilik var?
  6. Bug History (0.10) — gecmiste bug oldu mu?

Kullanim:
    from predictor import RiskPredictor
    rp = RiskPredictor()
    rp.load("./data/code_metadata.json")
    risk = rp.predict_function("generate")
    top10 = rp.top_risks(10)
"""

import json
import logging
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


@dataclass
class RiskFeatures:
    """Bir fonksiyonun risk faktorleri (0-1 arasi, 1 = yuksek risk)."""

    churn: float = 0.0
    complexity: float = 0.0
    test_coverage: float = 0.0  # 1 = hic test yok
    author_exp: float = 0.0  # 1 = junior
    dependency_count: float = 0.0
    bug_history: float = 0.0  # 1 = gecmiste bug var


class RiskPredictor:
    """6 faktorlu agirlikli risk tahmin motoru."""

    WEIGHTS = {
        "churn": 0.25,
        "complexity": 0.20,
        "test_coverage": 0.20,
        "author_exp": 0.10,
        "dependency_count": 0.15,
        "bug_history": 0.10,
    }

    THRESHOLDS = {
        "critical": 0.8,
        "high": 0.6,
        "medium": 0.4,
        "low": 0.0,
    }

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._loaded = False

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False
        self._loaded = True
        return True

    # ------------------------------------------------------------------
    # Feature Extraction
    # ------------------------------------------------------------------

    def _get_chunk(self, func_name: str) -> Optional[Dict[str, Any]]:
        for c in self._chunks:
            if c.get("function_name") == func_name:
                return c
        return None

    def extract_features(self, func_name: str, fast: bool = False) -> RiskFeatures:
        """Fonksiyon icin tum risk faktorlerini cikar (Faz 3.2: gercek git verisi)."""
        ch = self._get_chunk(func_name)
        if not ch:
            return RiskFeatures()

        # Complexity (0-1): CC_max = 30
        cc = ch.get("complexity", 1)
        complexity = min(cc / 30.0, 1.0)

        # Test coverage (0-1): test var mi metadata'da?
        dep_count = len(ch.get("dependencies", []))
        test_fn = f"test_{func_name}"
        has_test = any(test_fn in c.get("function_name", "") for c in self._chunks)
        test_coverage = 0.0 if has_test else 1.0

        # Dependencies (0-1): 20+ bagimlilik = max risk
        dependency_count = min(dep_count / 20.0, 1.0)

        # Faz 3.2: Gercek git verisiyle churn ve author
        churn_val = 0.3  # varsayilan
        author_val = 0.3
        bug_hist = 0.0

        if not fast:
            try:
                from git_intel import GitAnalytics

                ga = GitAnalytics()
                ch_data = ga.get_function_churn(func_name)
                rate = ch_data.get("churn_rate", "low")
                churn_val = {"high": 0.9, "medium": 0.5, "low": 0.1}.get(rate, 0.3)
                change_count = ch_data.get("change_count", 0)
                if change_count > 20:
                    churn_val = 1.0  # asiri churn

                # Author experience: dosya yolundan hesapla
                file_path = ch.get("file", "")
                if file_path:
                    author_data = ga.get_author_experience(file_path)
                    level = author_data.get("experience_level", "mid")
                    author_val = {"junior": 0.8, "mid": 0.4, "senior": 0.1}.get(
                        level, 0.3
                    )
            except Exception:
                logger.debug(
                    "Git analytics not available, using default churn/author values"
                )

        # Bug history: mevcut tarama sonuclarindan
        try:
            from bug_scanner import BugHistory

            bh = BugHistory()
            hist = bh.get_trend()
            bug_hist = min(hist.get("samples", 0) / 10.0, 1.0)
        except Exception:
            logger.debug("Bug history not available, assuming no prior bugs")

        return RiskFeatures(
            churn=round(churn_val, 2),
            complexity=round(complexity, 2),
            test_coverage=round(test_coverage, 2),
            author_exp=round(author_val, 2),
            dependency_count=round(dependency_count, 2),
            bug_history=round(bug_hist, 2),
        )

    # ------------------------------------------------------------------
    # Risk Calculation
    # ------------------------------------------------------------------

    def calculate_risk(self, features: RiskFeatures) -> float:
        """Agirlikli risk skoru hesapla (0-1)."""
        score = (
            features.churn * self.WEIGHTS["churn"]
            + features.complexity * self.WEIGHTS["complexity"]
            + features.test_coverage * self.WEIGHTS["test_coverage"]
            + features.author_exp * self.WEIGHTS["author_exp"]
            + features.dependency_count * self.WEIGHTS["dependency_count"]
            + features.bug_history * self.WEIGHTS["bug_history"]
        )
        return round(min(score, 1.0), 3)

    def risk_level(self, score: float) -> str:
        """Risk skorunu seviyeye cevir."""
        for level, threshold in sorted(self.THRESHOLDS.items(), key=lambda x: -x[1]):
            if score >= threshold:
                return level
        return "low"

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def predict_function(self, func_name: str, fast: bool = False) -> Dict[str, Any]:
        """Tek fonksiyon icin risk tahmini."""
        ch = self._get_chunk(func_name)
        features = self.extract_features(func_name, fast=fast)
        score = self.calculate_risk(features)
        level = self.risk_level(score)

        critical = [
            name
            for name in [
                "churn",
                "complexity",
                "test_coverage",
                "author_exp",
                "dependency_count",
            ]
            if getattr(features, name) > 0.6
        ]

        return {
            "function": func_name,
            "file": ch.get("file", "?") if ch else "?",
            "line": ch.get("start_line", 0) if ch else 0,
            "risk_score": score,
            "risk_level": level,
            "critical_factors": critical,
            "recommendation": self._recommend(level, critical),
        }

    def predict_file(self, file_path: str) -> Dict[str, Any]:
        """Dosya bazinda risk tahmini."""
        funcs = [
            c.get("function_name", "")
            for c in self._chunks
            if c.get("file") == file_path and c.get("function_name")
        ]
        if not funcs:
            return {
                "file": file_path,
                "risk_score": 0.0,
                "risk_level": "low",
                "functions": 0,
            }
        risks = [self.predict_function(f) for f in funcs]
        scores = [r["risk_score"] for r in risks]
        return {
            "file": file_path,
            "risk_score": round(sum(scores) / len(scores), 3),
            "risk_level": self.risk_level(sum(scores) / len(scores)),
            "functions": len(funcs),
            "critical": [r for r in risks if r["risk_level"] == "critical"],
        }

    def top_risks(self, top_n: int = 10, fast: bool = False) -> List[Dict[str, Any]]:
        """En riskli fonksiyonlari sirala.

        Args:
            top_n: Donulecek sonuc sayisi.
            fast: True ise git analizini atla (web icin hizli mod).
        """
        results = []
        seen = set()
        # fast modda: tum fonksiyonlari degil, ilk 100'u tara
        chunks = self._chunks[:100] if fast else self._chunks
        for ch in chunks:
            fn = ch.get("function_name", "")
            if not fn or fn.startswith("_") or fn in seen:
                continue
            seen.add(fn)
            results.append(self.predict_function(fn, fast=fast))
        results.sort(key=lambda x: x["risk_score"], reverse=True)
        return results[:top_n]

    def summary(self, fast: bool = False) -> Dict[str, Any]:
        """Proje genel risk ozeti."""
        all_risks = []
        seen = set()
        chunks = self._chunks[:100] if fast else self._chunks
        for ch in chunks:
            fn = ch.get("function_name", "")
            if not fn or fn.startswith("_") or fn in seen:
                continue
            seen.add(fn)
            all_risks.append(self.predict_function(fn))
        levels = {"critical": 0, "high": 0, "medium": 0, "low": 0}
        for r in all_risks:
            levels[r["risk_level"]] += 1
        scores = [r["risk_score"] for r in all_risks]
        return {
            "total": len(all_risks),
            "by_level": levels,
            "avg_score": round(sum(scores) / max(len(scores), 1), 3),
            "top_risks": sorted(all_risks, key=lambda x: x["risk_score"], reverse=True)[
                :5
            ],
        }

    @staticmethod
    def _recommend(level: str, factors: list[str]) -> str:
        if level == "critical":
            return (
                f"Kritik risk. Hemen refaktor edilmeli. Faktorler: {', '.join(factors)}"
            )
        elif level == "high":
            return f"Yuksek risk. Ozellikle {', '.join(factors)} faktorleri iyilestirilmeli."
        elif level == "medium":
            return "Orta risk. İlerleyen sprintlerde ele alinmali."
        return "Dusuk risk. Mevcut haliyle devam edilebilir."
