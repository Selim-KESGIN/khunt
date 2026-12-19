"""
Custom Rule Engine — Faz 17.
Kullanici tanimli kural motoru. YAML/JSON formatinda kural yazimi,
test etme, ice/dişa aktarma.

Kural tipleri:
  - regex: duz regex eslesmesi
  - ast_pattern: AST yapi eslesmesi
  - keyword: anahtar kelime taramasi
  - composite: birden fazla alt kuralin AND/OR birlestirimi

Ornek kural (JSON):
  {{
    "rules": [
      {{
        "id": "CUSTOM-001",
        "severity": "error",
        "type": "regex",
        "pattern": "password\\\\s*=\\\\s*['\\\"]\\\\w+['\\\"]",
        "message": "Hardcoded password detected",
        "fix": "Use environment variables or secret manager",
        "cwe": "CWE-798",
        "file_filter": "*.py"
      }}
    ]
  }}

Kullanim:
    engine = CustomRuleEngine()
    engine.load_builtin()
    engine.load_file("my_rules.json")
    findings = engine.scan(code, file_path="app.py")
"""

import ast as ast_module
import json
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


@dataclass
class CustomRule:
    """Kullanici tanimli kural."""

    rule_id: str
    severity: str  # error, warning, info
    rule_type: str  # regex, keyword, ast_pattern, composite
    pattern: str = ""
    message: str = ""
    fix: str = ""
    cwe: str = ""
    file_filter: str = "*"
    sub_rules: List["CustomRule"] = field(default_factory=list)
    logic: str = "AND"  # composite rules: AND/OR
    enabled: bool = True
    max_matches: int = 0  # 0 = sinirsiz; kural basina dosya basina ust sinir


class CustomRuleEngine:
    """Kullanici tanimli kural motoru."""

    # Built-in kurallar
    BUILTIN_RULES = [
        CustomRule(
            rule_id="BUILTIN-NO-PRINT-DEBUG",
            severity="warning",
            rule_type="regex",
            pattern=r"^\s*print\s*\(.*\)\s*#\s*[Dd][Ee][Bb][Uu][Gg]",
            message="Debug print statement found — remove before production",
            fix="Use logger.debug() or remove the print statement",
            cwe="",
            file_filter="*.py",
        ),
        CustomRule(
            rule_id="BUILTIN-LONG-LINE",
            severity="info",
            rule_type="regex",
            pattern=r"^.{120,}$",
            message="Line exceeds 120 characters",
            fix="Break into multiple lines",
            cwe="",
            file_filter="*.py",
        ),
        CustomRule(
            rule_id="BUILTIN-FIXME-TODO",
            severity="info",
            rule_type="regex",
            pattern=r"#\s*(FIXME|HACK|XXX|TEMP)",
            message="Temporary code marker found",
            fix="Address the issue and remove the marker",
            cwe="",
            file_filter="*.py",
        ),
        CustomRule(
            rule_id="BUILTIN-PDB-IMPORT",
            severity="error",
            rule_type="regex",
            pattern=r"import\s+pdb",
            message="pdb debugger import — must not be in production",
            fix="Remove pdb import before deploying",
            cwe="CWE-489",
            file_filter="*.py",
        ),
        CustomRule(
            rule_id="BUILTIN-CONSOLE-LOG",
            severity="info",
            rule_type="regex",
            pattern=r"console\.(log|warn|error)\s*\(",
            message="Browser console statement found",
            fix="Use proper logging framework",
            cwe="",
            file_filter="*.js",
        ),
    ]

    def __init__(self) -> None:
        self._rules: List[CustomRule] = []

    def load_builtin(self) -> None:
        """Built-in kurallari yukle."""
        self._rules.extend(self.BUILTIN_RULES)

    def load_file(self, path: str) -> bool:
        """YAML/JSON dosyasindan kural yukle."""
        p = Path(path)
        if not p.exists():
            logger.warning(f"Kural dosyasi bulunamadi: {path}")
            return False
        try:
            with open(p, "r", encoding="utf-8") as f:
                if p.suffix in (".yaml", ".yml"):
                    import yaml

                    data = yaml.safe_load(f)
                else:
                    data = json.load(f)
            count = self._parse_rules(data.get("rules", []))
            logger.info(f"{count} kural yuklendi: {path}")
            return True
        except Exception as e:
            logger.error(f"Kural yukleme hatasi: {e}")
            return False

    def load_dir(self, path: str) -> int:
        """Dizindeki tum kural dosyalarini yukler (kitaplik).

        *.yaml / *.yml / *.json; sirali (deterministik). Donus: yuklenen
        kural adedi. Bozuk dosya uzerine gecilir (kayit tutulur, digerleri
        yuklenmeye devam eder).
        """
        p = Path(path)
        if not p.is_dir():
            logger.warning(f"Kural dizini bulunamadi: {path}")
            return 0
        toplam = 0
        for dosya in sorted(p.iterdir()):
            if dosya.suffix in (".yaml", ".yml", ".json") and dosya.is_file():
                before = len(self._rules)
                if self.load_file(str(dosya)):
                    toplam += len(self._rules) - before
                else:
                    logger.error(f"Kural dosyasi atlandi: {dosya}")
        return toplam

    def load_json(self, rules_json: str) -> int:
        """JSON string'den kural yukle."""
        data = json.loads(rules_json)
        return self._parse_rules(data.get("rules", []))

    def _parse_rules(self, rules_data: List[Dict[str, Any]]) -> int:
        count = 0
        for rd in rules_data:
            sub_rules = [
                CustomRule(
                    rule_id=sr.get("id", sr.get("rule_id", f"SUB-{count}")),
                    severity=sr.get("severity", "warning"),
                    rule_type=sr.get("type", sr.get("rule_type", "regex")),
                    pattern=sr.get("pattern", ""),
                    message=sr.get("message", ""),
                    fix=sr.get("fix", ""),
                    cwe=sr.get("cwe", ""),
                    file_filter=sr.get("file_filter", "*"),
                    logic=sr.get("logic", "AND"),
                    enabled=sr.get("enabled", True),
                    max_matches=int(sr.get("max_matches", 0) or 0),
                )
                for sr in rd.get("sub_rules", [])
            ]
            rule = CustomRule(
                rule_id=rd.get("id", f"CUSTOM-{count}"),
                severity=rd.get("severity", "warning"),
                rule_type=rd.get("type", "regex"),
                pattern=rd.get("pattern", ""),
                message=rd.get("message", ""),
                fix=rd.get("fix", ""),
                cwe=rd.get("cwe", ""),
                file_filter=rd.get("file_filter", "*"),
                sub_rules=sub_rules,
                logic=rd.get("logic", "AND"),
                enabled=rd.get("enabled", True),
                max_matches=int(rd.get("max_matches", 0) or 0),
            )
            self._rules.append(rule)
            count += 1
        return count

    def scan(self, text: str, file_path: str = "") -> List[Dict[str, Any]]:
        """Metni tum kurallarla tara (kural basina TUM eslesmeler)."""
        findings: List[Dict[str, Any]] = []
        filename = Path(file_path).name if file_path else ""

        for rule in self._rules:
            if not rule.enabled:
                continue
            if not self._match_filter(rule.file_filter, filename):
                continue
            eval_fn = self._RULE_EVALUATORS.get(rule.rule_type)
            if eval_fn:
                findings.extend(eval_fn(self, rule, text, file_path))

        return findings

    _RULE_EVALUATORS = {
        "composite": lambda s, r, t, fp: s._eval_composite(r, t, fp),
        "regex": lambda s, r, t, fp: s._eval_regex(r, t, fp),
        "keyword": lambda s, r, t, fp: s._eval_keyword(r, t, fp),
        "ast_pattern": lambda s, r, t, fp: s._eval_ast(r, t, fp),
    }

    def _eval_regex(
        self, rule: CustomRule, text: str, file_path: str
    ) -> List[Dict[str, Any]]:
        bulgular: List[Dict[str, Any]] = []
        try:
            for m in re.finditer(rule.pattern, text, re.MULTILINE):
                if rule.max_matches and len(bulgular) >= rule.max_matches:
                    break
                line_no = text[: m.start()].count("\n") + 1
                bulgular.append(
                    {
                        "rule_id": rule.rule_id,
                        "severity": rule.severity,
                        "message": rule.message,
                        "location": f"{file_path}:{line_no}",
                        "matched": m.group(0)[:80],
                        "fix": rule.fix,
                        "cwe": rule.cwe,
                        "type": "custom_regex",
                    }
                )
        except re.error:
            logger.debug(f"Invalid regex in rule {rule.rule_id}")
        return bulgular

    def _eval_keyword(
        self, rule: CustomRule, text: str, file_path: str
    ) -> List[Dict[str, Any]]:
        bulgular: List[Dict[str, Any]] = []
        keywords = [k.strip() for k in rule.pattern.split(",") if k.strip()]
        text_lower = text.lower()
        for kw in keywords:
            kw_lower = kw.lower()
            baslangic = 0
            while True:
                idx = text_lower.find(kw_lower, baslangic)
                if idx < 0:
                    break
                line_no = text_lower[:idx].count("\n") + 1
                bulgular.append(
                    {
                        "rule_id": rule.rule_id,
                        "severity": rule.severity,
                        "message": rule.message,
                        "location": f"{file_path}:{line_no}",
                        "matched": kw,
                        "fix": rule.fix,
                        "cwe": rule.cwe,
                        "type": "custom_keyword",
                    }
                )
                baslangic = idx + 1
                if rule.max_matches and len(bulgular) >= rule.max_matches:
                    break
            if rule.max_matches and len(bulgular) >= rule.max_matches:
                break
        return bulgular

    def _eval_ast(
        self, rule: CustomRule, text: str, file_path: str
    ) -> List[Dict[str, Any]]:
        bulgular: List[Dict[str, Any]] = []
        try:
            tree = ast_module.parse(text)
            pattern = rule.pattern  # AST node type: "Call", "Assign", etc.
            for node in ast_module.walk(tree):
                if rule.max_matches and len(bulgular) >= rule.max_matches:
                    break
                if type(node).__name__ == pattern:
                    bulgular.append(
                        {
                            "rule_id": rule.rule_id,
                            "severity": rule.severity,
                            "message": rule.message,
                            "location": f"{file_path}:{getattr(node, 'lineno', 1)}",
                            "matched": pattern,
                            "fix": rule.fix,
                            "cwe": rule.cwe,
                            "type": "custom_ast",
                        }
                    )
        except SyntaxError:
            pass
        return bulgular

    def _eval_composite(
        self, rule: CustomRule, text: str, file_path: str
    ) -> List[Dict[str, Any]]:
        sub_results: List[bool] = []
        for sr in rule.sub_rules:
            eval_fn = self._RULE_EVALUATORS.get(sr.rule_type)
            sonuc = eval_fn(self, sr, text, file_path) if eval_fn else []
            sub_results.append(len(sonuc) > 0)

        if not sub_results:
            return []

        triggered = all(sub_results) if rule.logic == "AND" else any(sub_results)
        if triggered:
            return [
                {
                    "rule_id": rule.rule_id,
                    "severity": rule.severity,
                    "message": rule.message,
                    "location": file_path,
                    "matched": f"Composite ({rule.logic}): {sum(sub_results)}/{len(sub_results)}",
                    "fix": rule.fix,
                    "cwe": rule.cwe,
                    "type": "custom_composite",
                }
            ]
        return []

    @staticmethod
    def _match_filter(file_filter: str, filename: str) -> bool:
        if file_filter == "*":
            return True
        import fnmatch

        return fnmatch.fnmatch(filename, file_filter)

    def test_rule(
        self, rule_id: str, test_code: str, file_path: str = "test.py"
    ) -> Dict[str, Any]:
        """Tek bir kurali test et."""
        for rule in self._rules:
            if rule.rule_id == rule_id:
                eval_fn = self._RULE_EVALUATORS.get(rule.rule_type)
                bulgular = eval_fn(self, rule, test_code, file_path) if eval_fn else []
                return {
                    "rule_id": rule_id,
                    "triggered": len(bulgular) > 0,
                    "finding": bulgular[0] if bulgular else None,
                    "bulgu_sayisi": len(bulgular),
                }
        return {"error": f"Rule '{rule_id}' not found"}

    def export_rules(self, path: str) -> str:
        """Tum kurallari JSON dosyasina aktar."""
        rules_data = {
            "rules": [
                {
                    "id": r.rule_id,
                    "type": r.rule_type,
                    "severity": r.severity,
                    "pattern": r.pattern,
                    "message": r.message,
                    "fix": r.fix,
                    "cwe": r.cwe,
                    "file_filter": r.file_filter,
                    "enabled": r.enabled,
                    "max_matches": r.max_matches,
                }
                for r in self._rules
            ]
        }
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rules_data, indent=2, ensure_ascii=False))
        return str(p)

    def list_rules(self) -> List[Dict[str, Any]]:
        """Tum kurallari listele."""
        return [
            {
                "id": r.rule_id,
                "type": r.rule_type,
                "severity": r.severity,
                "message": r.message,
                "enabled": r.enabled,
            }
            for r in self._rules
        ]

    def enable_rule(self, rule_id: str) -> bool:
        for r in self._rules:
            if r.rule_id == rule_id:
                r.enabled = True
                return True
        return False

    def disable_rule(self, rule_id: str) -> bool:
        for r in self._rules:
            if r.rule_id == rule_id:
                r.enabled = False
                return True
        return False
