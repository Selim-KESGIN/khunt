"""
Smart Risk Scoring — Faz 2.3.
Agirlikli + Bayesian yaklasimla birlestirilmis risk skoru.

AnalyzerContext + RuleChainEngine sonuclarini tek bir skorda birlestirir.
Gecmis veri varsa Bayesian guncelleme yapar.

Kullanim:
    model = SmartRiskModel()
    model.load_history()
    score = model.evaluate(context_result, rule_findings)
"""

import json
import logging
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

logger = logging.getLogger(__name__)

HISTORY_PATH = "./data/risk_history.json"


class SmartRiskModel:
    """Agirliklandirilmis + Bayes risk modeli.

    Iki asamali skorlama:
      1. Base risk = AnalyzerContext combined_risk (agirlikli analizor skoru)
      2. Rule penalty = RuleChain findings (her triggered kural skor ekler)
      3. Bayesian adjustment = gecmis veri varsa onceki skorla birlestir

    Final skor = base * 0.6 + rule_penalty * 0.3 + bayes * 0.1
    """

    # Rule severity penalty
    RULE_PENALTY = {
        "critical": 0.30,
        "high": 0.20,
        "medium": 0.10,
        "low": 0.05,
        "info": 0.02,
    }

    def __init__(self) -> None:
        self._history: List[Dict[str, Any]] = []
        self._bayes_priors: Dict[str, Tuple[float, int]] = {}

    def load_history(self, path: str = HISTORY_PATH) -> bool:
        """Gecmis risk skorlarini yukle ve Bayesian prior hesapla."""
        try:
            p = Path(path)
            if p.exists():
                self._history = json.loads(p.read_text())
        except Exception:
            logger.debug("Failed to load risk history — starting fresh")

        # Function bazinda prior hesapla
        priors: Dict[str, List[float]] = defaultdict(list)
        for entry in self._history:
            fn = entry.get("function", "")
            score = entry.get("risk_score", 0.0)
            if fn and 0 <= score <= 1:
                priors[fn].append(score)

        for fn, scores in priors.items():
            mean = sum(scores) / len(scores)
            self._bayes_priors[fn] = (mean, len(scores))

        logger.info(
            f"Bayes priors: {len(self._bayes_priors)} functions from "
            f"{len(self._history)} history entries"
        )
        return True

    def evaluate(
        self,
        context_result: Dict[str, Any],
        rule_findings: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """Tum faktorleri birlestirerek nihai risk skoru hesapla."""

        func_name = context_result.get("function", "unknown")

        # 1. Base risk (AnalyzerContext)
        base_risk = context_result.get("combined_risk", 0.0)

        # 2. Rule chain penalty
        rule_penalty = 0.0
        triggered_rules: list[Any] = []
        for finding in rule_findings:
            penalty = self.RULE_PENALTY.get(finding["severity"], 0.0)
            # Ayni severity'de coklu kural: diminishing returns
            rule_penalty += penalty * (0.8 ** len(triggered_rules))
            triggered_rules.append(finding)

        rule_penalty = min(rule_penalty, 0.5)

        # 3. Bayesian adjustment
        prior = self._bayes_priors.get(func_name)
        if prior and prior[1] >= 3:
            prior_mean, confidence = prior
            # Bayes: yeni skor = (prior_mean * confidence + current * 1) / (confidence + 1)
            current_combined = base_risk * 0.6 + rule_penalty * 0.3
            bayes_score = (prior_mean * confidence + current_combined) / (
                confidence + 1
            )
            bayes_weight = min(0.3, confidence / 10)  # max 30% weight for history
        else:
            bayes_score = 0.0
            bayes_weight = 0.0

        # Final
        final_score = (
            base_risk * (0.6 - bayes_weight / 2)
            + rule_penalty * (0.3 - bayes_weight / 2)
            + bayes_score * bayes_weight
        )
        final_score = round(min(1.0, max(0.0, final_score)), 3)

        level = (
            "critical"
            if final_score > 0.7
            else (
                "high"
                if final_score > 0.5
                else "medium" if final_score > 0.3 else "low"
            )
        )

        # Save to history
        self._save_to_history(
            func_name, base_risk, final_score, len(triggered_rules), level
        )

        return {
            "function": func_name,
            "base_risk": round(base_risk, 3),
            "rule_penalty": round(rule_penalty, 3),
            "bayes_adjustment": round(bayes_score, 3) if prior else None,
            "bayes_weight": round(bayes_weight, 3),
            "final_score": final_score,
            "risk_level": level,
            "triggered_rules": len(triggered_rules),
            "rule_findings": triggered_rules,
            "summary": self._summarize(level, triggered_rules, base_risk),
        }

    def _save_to_history(
        self, func_name: str, base: float, final: float, rules: int, level: str
    ) -> None:
        from datetime import datetime

        entry = {
            "timestamp": datetime.now().isoformat(),
            "function": func_name,
            "base_risk": base,
            "risk_score": final,
            "triggered_rules": rules,
            "level": level,
        }
        self._history.append(entry)
        if len(self._history) > 500:
            self._history = self._history[-500:]
        try:
            Path(HISTORY_PATH).parent.mkdir(parents=True, exist_ok=True)
            Path(HISTORY_PATH).write_text(json.dumps(self._history, indent=2))
        except Exception:
            logger.debug("Failed to persist risk history — continuing")

    @staticmethod
    def _summarize(level: str, findings: List[Dict[str, Any]], base: float) -> str:
        parts = []
        if level == "critical":
            parts.append("🔴 CRITICAL: Immediate action required")
        elif level == "high":
            parts.append("🟡 HIGH: Address in current sprint")
        elif level == "medium":
            parts.append("🟠 MEDIUM: Plan for next sprint")
        else:
            parts.append("🟢 LOW: Monitor")

        if findings:
            rules = [f["rule_id"] for f in findings[:3]]
            parts.append(f"Rules triggered: {', '.join(rules)}")

        if base > 0.5:
            parts.append("Base analyzer risk is elevated")

        return " | ".join(parts)
