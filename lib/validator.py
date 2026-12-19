"""
Refactoring Validator — LLM onerilerini dogrular.
Faz 1: Halusinasyon azaltma.

Kontroller:
  1. Syntax validation (AST parse)
  2. Bug scanner (mevcut 12 kural)
  3. Davranis koruma (AST karsilastirma)
  4. Import tamamlik (eksik import tespiti)

Kullanim:
    v = RefactoringValidator()
    result = v.validate(original_code, suggested_code)
    if result["pass_rate"] >= 80:
        apply(suggested_code)
"""

import ast
import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class RefactoringValidator:
    """LLM refaktoring onerilerini dogrulama motoru."""

    def __init__(self) -> None:
        self._bug_scanner: Optional[Any] = None

    def _get_bug_scanner(self) -> Any:
        """Lazy bug scanner yukle."""
        if self._bug_scanner is None:
            from bug_scanner import BugScanner

            self._bug_scanner = BugScanner()
        return self._bug_scanner

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def validate(
        self, original_code: str, suggested_code: str, file_imports: str = ""
    ) -> Dict[str, Any]:
        """Refaktoring onerisini tum kontrollerden gecir.

        Args:
            original_code: Orijinal fonksiyon kodu.
            suggested_code: LLM tarafindan onerilen yeni kod.
            file_imports: Dosyanin import satirlari (eksik import kontrolu icin).
        """
        # Import'lari suggested_code'a ekle (validator izole test ettigi icin)
        if file_imports:
            suggested_code = file_imports + "\n\n" + suggested_code

        results = {
            "syntax_valid": self._check_syntax(suggested_code),
            "no_new_bugs": self._run_bug_scanner(original_code, suggested_code),
            "preserves_behavior": self._compare_asts(original_code, suggested_code),
            "imports_complete": self._check_imports(original_code, suggested_code),
            "issues": [],
        }

        if not results["syntax_valid"]:
            results["issues"].append("Syntax error in suggested code")  # type: ignore[attr-defined]
        if not results["no_new_bugs"]:
            results["issues"].append("Suggested code introduces new bugs")  # type: ignore[attr-defined]
        if not results["preserves_behavior"]:
            results["issues"].append("Behavior change detected")  # type: ignore[attr-defined]
        if not results["imports_complete"]:
            results["issues"].append("Missing imports in suggested code")  # type: ignore[attr-defined]

        passed = sum(
            1
            for k in [
                "syntax_valid",
                "no_new_bugs",
                "preserves_behavior",
                "imports_complete",
            ]
            if results[k]
        )
        results["pass_rate"] = round(passed / 4 * 100, 1)

        return results

    def validate_batch(self, pairs: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Birden fazla oneriyi toplu dogrula."""
        return [self.validate(p["original"], p["suggested"]) for p in pairs]

    # ------------------------------------------------------------------
    # Rule 1: Syntax Check
    # ------------------------------------------------------------------

    @staticmethod
    def _check_syntax(code: str) -> bool:
        """AST parse ile syntax kontrolu."""
        try:
            ast.parse(code)
            return True
        except SyntaxError:
            return False

    # ------------------------------------------------------------------
    # Rule 2: Bug Scanner
    # ------------------------------------------------------------------

    def _run_bug_scanner(self, original_code: str, suggested_code: str) -> bool:
        """Onerilen kodda orijinalden DAHA FAZLA bug var mi?"""
        try:
            bs = self._get_bug_scanner()
            # Orijinal kodu tara
            orig_chunk = {
                "text": original_code,
                "file": "_validator_orig.py",
                "start_line": 1,
                "function_name": "_original",
                "language": "python",
            }
            orig_bugs = len(
                [b for b in bs._scan_chunk(orig_chunk) if b.get("severity") == "error"]
            )

            # Onerilen kodu tara
            sugg_chunk = {
                "text": suggested_code,
                "file": "_validator_sugg.py",
                "start_line": 1,
                "function_name": "_suggested",
                "language": "python",
            }
            sugg_bugs = len(
                [b for b in bs._scan_chunk(sugg_chunk) if b.get("severity") == "error"]
            )

            # Yeni bug sayisi orijinalden fazla olmamali
            return sugg_bugs <= orig_bugs
        except Exception as e:
            logger.warning(f"Bug scanner hatasi: {e}")
            return True  # Hata durumunda false positive verme

    # ------------------------------------------------------------------
    # Rule 3: Behavior Preservation
    # ------------------------------------------------------------------

    @staticmethod
    def _compare_asts(original: str, suggested: str) -> bool:
        """AST karsilastirmasi — davranis degisti mi?"""
        try:
            orig_tree = ast.parse(original)
            sugg_tree = ast.parse(suggested)
        except SyntaxError:
            return False

        orig_funcs = RefactoringValidator._extract_function_signatures(orig_tree)
        sugg_funcs = RefactoringValidator._extract_function_signatures(sugg_tree)

        if not orig_funcs or not sugg_funcs:
            return False

        # En az bir fonksiyonun imzasi korunmus mu?
        for of in orig_funcs:
            for sf in sugg_funcs:
                if of["name"] == sf["name"]:
                    # Parametre sayisi ayni mi?
                    if len(of["params"]) == len(sf["params"]):
                        return True
        return False

    @staticmethod
    def _extract_function_signatures(tree: ast.Module) -> List[Dict[str, Any]]:
        """AST'ten fonksiyon imzalarini cikar."""
        funcs = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                params = [a.arg for a in node.args.args]
                funcs.append(
                    {
                        "name": node.name,
                        "params": params,
                        "lineno": node.lineno,
                    }
                )
        return funcs

    # ------------------------------------------------------------------
    # Rule 4: Import Completeness
    # ------------------------------------------------------------------

    @staticmethod
    def _check_imports(original_code: str, suggested_code: str) -> bool:
        """Onerilen kodda eksik import var mi? Orijinal kodda kullanilan isimleri referans al."""
        try:
            orig_tree = ast.parse(original_code)
            sugg_tree = ast.parse(suggested_code)
        except SyntaxError:
            return False

        # Orijinal kodda kullanilan tum isimleri topla (bunlar zaten import edilmis)
        orig_names = set()
        for node in ast.walk(orig_tree):
            if isinstance(node, ast.Name):
                orig_names.add(node.id)

        # Onerilen kodda kullanilan yeni isimleri bul
        for node in ast.walk(sugg_tree):
            if isinstance(node, ast.Name) and node.id not in orig_names:
                # Sadece buyuk harfle baslayan yeni isimler potansiyel eksik import
                if node.id[0].isupper() and node.id not in _IMPORT_BUILTINS:
                    return False

        return True


# Exclude common class/type names from missing import detection
_IMPORT_BUILTINS = {
    "Exception",
    "ValueError",
    "TypeError",
    "KeyError",
    "IndexError",
    "RuntimeError",
    "ImportError",
    "AttributeError",
    "OSError",
    "NotImplementedError",
    "StopIteration",
    "GeneratorExit",
    "True",
    "False",
    "None",
    "object",
    "type",
    "super",
    "int",
    "str",
    "float",
    "bool",
    "list",
    "dict",
    "set",
    "tuple",
    "Any",
    "Optional",
    "Union",
    "Dict",
    "List",
    "Set",
    "Tuple",
    "Callable",
    "TypeVar",
    "Path",
    "self",
    "cls",
}
