"""
Rule Chain Engine — Faz 2.2.
YAML/JSON tabanli zincir kurallar ile cross-analyzer tespit.

Birden fazla analizor sonucunu birlestiren kural zincirleri:
  - "Hem SQL injection var hem churn yuksek" → CRITICAL
  - "Complexity > 15 VE test yok VE 3+ kisi degistirmis" → HIGH
  - "God class VE bug var VE churn yuksek" → CRITICAL

Kullanim:
    engine = RuleChainEngine()
    engine.load_rules("rules.yaml")
    findings = engine.evaluate(analyzer_context, "generate")
"""

import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


@dataclass
class ChainCondition:
    """Tek bir kural zinciri kosulu."""

    analyzer: str  # analyzer adi (bug_scanner, reviewer, etc.)
    field: str  # dot.notasyon ile alan (details.total_bugs)
    op: str  # operator: eq, neq, gt, gte, lt, lte, contains, regex
    value: Any  # karsilastirma degeri


@dataclass
class ChainRule:
    """Birden fazla kosulun birlestigi kural."""

    rule_id: str
    conditions: List[ChainCondition]
    severity: str  # critical, high, medium, low, info
    logic: str = "AND"  # AND (tum kosullar) veya OR (herhangi biri)
    message: str = ""
    recommendation: str = ""


class RuleChainEngine:
    """Kural zinciri motoru. Analizor sonuclarini birlestirir."""

    # Built-in kural zincirleri
    BUILTIN_RULES = [
        ChainRule(
            rule_id="CRITICAL-SQL-CHURN",
            conditions=[
                ChainCondition("bug_scanner", "details.total_bugs", "gt", 0),
                ChainCondition("git_intel", "score", "gt", 0.5),
            ],
            severity="critical",
            logic="AND",
            message="SQL injection risk in high-churn code",
            recommendation="Immediate fix required — parameterize queries AND stabilize code",
        ),
        ChainRule(
            rule_id="HIGH-COMPLEXITY-UNTESTED",
            conditions=[
                ChainCondition("reviewer", "details.complexity", "gt", 10),
                ChainCondition("test_coverage", "details.has_tests", "eq", False),
            ],
            severity="high",
            logic="AND",
            message="High complexity function without tests",
            recommendation="Add unit tests and consider splitting into smaller functions",
        ),
        ChainRule(
            rule_id="CRITICAL-MULTI-BUG-CHURN",
            conditions=[
                ChainCondition("bug_scanner", "details.errors", "gt", 0),
                ChainCondition("predictor", "score", "gt", 0.5),
                ChainCondition("git_intel", "score", "gt", 0.5),
            ],
            severity="critical",
            logic="AND",
            message="Multiple bugs + high risk + high churn — triple threat",
            recommendation="Prioritize: fix bugs first, then refactor, then add tests",
        ),
        ChainRule(
            rule_id="HIGH-EVAL-CHURN",
            conditions=[
                ChainCondition("bug_scanner", "details.total_bugs", "gt", 0),
                ChainCondition("predictor", "score", "gt", 0.3),
            ],
            severity="high",
            logic="OR",
            message="Security risk or elevated predictor score",
            recommendation="Review security findings and risk factors",
        ),
        ChainRule(
            rule_id="MEDIUM-LOW-COVERAGE-COMPLEX",
            conditions=[
                ChainCondition("reviewer", "details.complexity", "gt", 5),
                ChainCondition("test_coverage", "details.coverage_ratio", "lt", 0.3),
            ],
            severity="medium",
            logic="AND",
            message="Moderate complexity with low test coverage",
            recommendation="Add tests to cover edge cases",
        ),
    ]

    def __init__(self) -> None:
        self._rules: List[ChainRule] = list(self.BUILTIN_RULES)

    def load_rules(self, path: str) -> bool:
        """YAML/JSON dosyasindan kural yukle."""
        try:
            p = Path(path)
            if not p.exists():
                logger.warning(f"Kural dosyasi bulunamadi: {path}")
                return False

            with open(p, "r", encoding="utf-8") as f:
                if p.suffix in (".yaml", ".yml"):
                    import yaml

                    data = yaml.safe_load(f)
                else:
                    data = json.load(f)

            for rule_data in data.get("rules", []):
                conditions = [
                    ChainCondition(**c) for c in rule_data.get("conditions", [])
                ]
                rule = ChainRule(
                    rule_id=rule_data.get("id", "CUSTOM"),
                    conditions=conditions,
                    severity=rule_data.get("severity", "medium"),
                    logic=rule_data.get("logic", "AND"),
                    message=rule_data.get("message", ""),
                    recommendation=rule_data.get("recommendation", ""),
                )
                self._rules.append(rule)

            logger.info(f"{len(data.get('rules', []))} kural yuklendi: {path}")
            return True
        except Exception as e:
            logger.error(f"Kural yukleme hatasi: {e}")
            return False

    def _get_field(self, data: Dict[str, Any], field_path: str) -> Any:
        """dot.notasyon ile nested dict'ten deger al."""
        parts = field_path.split(".")
        current = data
        for part in parts:
            if isinstance(current, dict):
                current = current.get(part)  # type: ignore[assignment]
            else:
                return None
        return current

    def _check_condition(
        self, condition: ChainCondition, context: Dict[str, Any]
    ) -> bool:
        """Tek bir kosulu kontrol et."""
        analyzer_data = context.get("analyzers", {}).get(condition.analyzer, {})
        actual = self._get_field(analyzer_data, condition.field)

        if actual is None:
            return False

        op = condition.op
        expected = condition.value
        try:
            if op == "regex":
                return self._op_regex(actual, expected)
            handler = self._OP_HANDLERS.get(op)
            if handler:
                return bool(handler(actual, expected))  # type: ignore[no-untyped-call]
            return False
        except (TypeError, ValueError):
            return False

    _OP_HANDLERS = {
        "eq": lambda a, e: a == e,
        "neq": lambda a, e: a != e,
        "gt": lambda a, e: a > e,
        "gte": lambda a, e: a >= e,
        "lt": lambda a, e: a < e,
        "lte": lambda a, e: a <= e,
        "contains": lambda a, e: str(e).lower() in str(a).lower(),
    }

    @staticmethod
    def _op_regex(actual: Any, expected: str) -> bool:
        import re

        return bool(re.search(str(expected), str(actual)))

    def evaluate(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Tum kurallari context'e karsi degerlendir."""
        findings = []

        for rule in self._rules:
            results = [self._check_condition(c, context) for c in rule.conditions]

            if rule.logic == "AND":
                triggered = all(results) if results else False
            else:
                triggered = any(results) if results else False

            if triggered:
                findings.append(
                    {
                        "rule_id": rule.rule_id,
                        "severity": rule.severity,
                        "message": rule.message,
                        "recommendation": rule.recommendation,
                        "matched_conditions": [
                            c.field for c, r in zip(rule.conditions, results) if r
                        ],
                    }
                )

        # Severity'ye gore sirala
        sev_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
        findings.sort(key=lambda f: sev_order.get(str(f.get("severity", "")), 5))

        return findings

    def save_rules(self, path: str) -> str:
        """Mevcut kurallari JSON dosyasina kaydet."""
        rules_data = {
            "rules": [
                {
                    "id": r.rule_id,
                    "conditions": [
                        {
                            "analyzer": c.analyzer,
                            "field": c.field,
                            "op": c.op,
                            "value": c.value,
                        }
                        for c in r.conditions
                    ],
                    "severity": r.severity,
                    "logic": r.logic,
                    "message": r.message,
                    "recommendation": r.recommendation,
                }
                for r in self._rules
            ]
        }
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rules_data, indent=2, ensure_ascii=False))
        return str(p)
