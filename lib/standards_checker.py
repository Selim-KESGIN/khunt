"""
Coding Rules Compliance Analyzer — 19. Analizör.
AI kodlama standartlarına uygunluğu tarar, ihlalleri ID'li raporlar.

AI Coding Standards (ai-coding-standards.md):
  CODING-001: Kod eksiltme        CODING-008: Fonksiyon uzunluğu
  CODING-002: Magic number        CODING-009: Parametre sayısı
  CODING-003: Docstring eksik     CODING-010: Nesting depth
  CODING-004: Type hint eksik     CODING-011: Dosya uzunluğu
  CODING-005: Circular import     CODING-012: Çıplak except
  CODING-006: Placeholder kod     CODING-013: time.sleep async
  CODING-007: CC aşımı            CODING-014: Docstring bölüm

Test Standards (test_standards.md):
  TEST-001: Test yazılmamış       TEST-003: AAA pattern
  TEST-002: Test isimlendirme     TEST-004: Modül eşleşmesi

Security:
  SEC-001: PII sızıntı            SEC-003: Hardcoded secret
  SEC-002: Injection risk

Review Protocol (code-review-protocol.md):
  REVIEW-001: Config attr         REVIEW-002: Metod imza

Deviation Process:
  DEVIATION-001: Onaysız ihlal    DEVIATION-002: Eksik format
"""

import ast
import json
import logging
import os
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import yaml

logger = logging.getLogger(__name__)

# =============================================================================
# Data Classes
# =============================================================================


@dataclass
class RuleDefinition:
    """YAML schema'dan yüklenen kural tanımı."""

    id: str
    name: str
    severity: str  # FAIL, WARN, INFO
    source_doc: str
    source_section: str
    description: str
    check: str
    automatable: bool
    params: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Violation:
    """Tespit edilen kural ihlali."""

    rule_id: str
    rule_name: str
    severity: str
    file: str
    function: str = ""
    line: int = 0
    message: str = ""
    suggestion: str = ""
    deviation: bool = False  # DEVIATION yorumu ile onaylanmış mı?


# =============================================================================
# YAML Schema Loader
# =============================================================================


def _load_rules_schema(schema_path: Optional[Path] = None) -> Dict[str, RuleDefinition]:
    """YAML kural şemasını yükler, RuleDefinition dict olarak döner."""
    if schema_path is None:
        schema_path = Path(__file__).parent / "coding_rules" / "rules_schema.yaml"
    if not schema_path.exists():
        logger.warning("rules_schema.yaml bulunamadi: %s", schema_path)
        return {}
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = yaml.safe_load(f)
    rules = {}
    for item in schema.get("rules", []):
        rd = RuleDefinition(**item)
        rules[rd.id] = rd
    return rules


def _load_scoring_schema(schema_path: Optional[Path] = None) -> Dict[str, Any]:
    """Skorlama ağırlıklarını YAML şemadan yükler."""
    if schema_path is None:
        schema_path = Path(__file__).parent / "coding_rules" / "rules_schema.yaml"
    if not schema_path.exists():
        return {
            "fail_deduction": 8,
            "warn_deduction": 3,
            "info_deduction": 1,
            "grade_thresholds": {"A": 90, "B": 80, "C": 65, "D": 50},
        }
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = yaml.safe_load(f)
    return schema.get(
        "scoring",
        {
            "fail_deduction": 8,
            "warn_deduction": 3,
            "info_deduction": 1,
            "grade_thresholds": {"A": 90, "B": 80, "C": 65, "D": 50},
        },
    )


# =============================================================================
# Utility Functions
# =============================================================================


def _get_project_python_files(project_dir: Path) -> List[Path]:
    """Proje dizinindeki tüm .py dosyalarını döner (data/, __pycache__, venv hariç)."""
    skip_dirs = {
        "data",
        "__pycache__",
        "venv",
        ".git",
        "logs",
        "models",
        "static",
        "templates",
        "docs",
        ".github",
        ".pytest_cache",
        "node_modules",
        ".venv",
        "env",
        ".tox",
        "dist",
        "build",
        "eggs",
        "__pypackages__",
    }
    python_files = []
    for root, dirs, filenames in os.walk(project_dir):
        dirs[:] = [d for d in dirs if d not in skip_dirs and not d.startswith(".")]
        for fname in filenames:
            if fname.endswith(".py") and fname != "__pycache__":
                python_files.append(Path(root) / fname)
    return sorted(python_files)


def _read_file_safe(file_path: Path) -> Optional[str]:
    """Dosyayı güvenli şekilde okur, hatada None döner."""
    try:
        return file_path.read_text(encoding="utf-8")
    except Exception:
        try:
            return file_path.read_text(encoding="latin-1")
        except Exception:
            logger.warning("Dosya okunamadi: %s", file_path)
            return None


def _parse_ast_safe(source: str, file_path: str = "<unknown>") -> Optional[ast.AST]:
    """Kaynak kodu AST'ye parse eder, hatada None döner."""
    try:
        return ast.parse(source)
    except SyntaxError as e:
        logger.debug("AST parse hatasi %s: %s", file_path, e)
        return None


# =============================================================================
# Module Level Visitors
# =============================================================================


class _MagicNumberVisitor(ast.NodeVisitor):
    """Magic number tespiti için AST gezgini (CODING-002)."""

    def __init__(
        self,
        checker: "AIStandardsChecker",
        violations: List[Violation],
        source_lines: List[str],
        fname: str,
    ) -> None:
        self.checker = checker
        self.violations = violations
        self.source_lines = source_lines
        self.fname = fname

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        for child in ast.walk(node):
            self._check_constant(node, child)

    def _check_constant(self, node: ast.FunctionDef, child: ast.AST) -> None:
        if not isinstance(child, ast.Constant):
            return
        val = child.value
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            return
        if val in (0, 1, -1, 2, None):
            return
        lineno = getattr(child, "lineno", 0)
        if 0 < lineno <= len(self.source_lines) and self._is_ignored_magic(
            val, self.source_lines[lineno - 1].strip()
        ):
            return
        self.violations.append(
            self.checker._v(
                "CODING-002",
                self.fname,
                lineno,
                f"Magic number: {val}",
                f"Adlandırılmış bir sabit tanımlayın (örn: MAX_RETRIES = {val})",
                function=node.name,
            )
        )

    @staticmethod
    def _is_ignored_magic(val: Any, line_text: str) -> bool:
        lower_line = line_text.lower()
        if val == 100 and (
            "%" in line_text or "percent" in lower_line or "coverage" in lower_line
        ):
            return True
        if val == 100 and any(
            kw in lower_line for kw in ("100", "percentage", "denominator")
        ):
            return True
        if val == 10 and any(kw in lower_line for kw in ("top", "limit", "max")):
            return True
        return False


class _DocstringVisitor(ast.NodeVisitor):
    """Missing docstring tespiti için AST gezgini (CODING-003)."""

    def __init__(
        self, checker: "AIStandardsChecker", violations: List[Violation], fname: str
    ) -> None:
        self.checker = checker
        self.violations = violations
        self.fname = fname

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._check_public_docstring(
            node, f"Public fonksiyon '{node.name}()' docstring içermiyor"
        )
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self._check_public_docstring(
            node, f"Public sınıf '{node.name}' docstring içermiyor"
        )
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._check_public_docstring(
            node, f"Public async fonksiyon '{node.name}()' docstring içermiyor"
        )
        self.generic_visit(node)

    def _check_public_docstring(self, node: Any, msg: str) -> None:
        if node.name.startswith("_"):
            return
        doc = ast.get_docstring(node)
        if doc is not None and len(doc.strip()) >= 5:
            return
        suggestion = (
            "Docstring ekleyin (Amaç, Args, Returns, Raises)."
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            else "Docstring ekleyin."
        )
        self.violations.append(
            self.checker._v(
                "CODING-003",
                self.fname,
                node.lineno,
                msg,
                suggestion,
                function=node.name,
            )
        )


class _TypeHintVisitor(ast.NodeVisitor):
    """Missing type hints tespiti için AST gezgini (CODING-004)."""

    def __init__(
        self, checker: "AIStandardsChecker", violations: List[Violation], fname: str
    ) -> None:
        self.checker = checker
        self.violations = violations
        self.fname = fname

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._check_func(node)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._check_func(node, prefix="async ")
        self.generic_visit(node)

    def _check_func(self, node: Any, prefix: str = "") -> None:
        if node.name.startswith("_") and node.name != "__init__":
            return
        missing = [
            arg.arg
            for arg in node.args.args
            if arg.arg not in ("self", "cls") and arg.annotation is None
        ]
        if node.returns is None and node.name != "__init__":
            missing.append("-> return type")
        if not missing:
            return
        self.violations.append(
            self.checker._v(
                "CODING-004",
                self.fname,
                node.lineno,
                f"{prefix}'{node.name}()' type hint eksik: {', '.join(missing)}",
                "Parametre ve dönüş tipi açıklamaları ekleyin.",
                function=node.name,
            )
        )


class _DocstringSectionVisitor(ast.NodeVisitor):
    """Docstring bölüm eksikliği tespiti için AST gezgini (CODING-014)."""

    def __init__(
        self, checker: "AIStandardsChecker", violations: List[Violation], fname: str
    ) -> None:
        self.checker = checker
        self.violations = violations
        self.fname = fname

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._check_sections(node)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._check_sections(node)
        self.generic_visit(node)

    def _check_sections(self, node: Any) -> None:
        if node.name.startswith("_"):
            return
        doc = ast.get_docstring(node)
        if doc is None:
            return
        missing_sections = []
        if "Args:" not in doc and "Arguments:" not in doc:
            missing_sections.append("Args")
        self._check_returns_section(node, doc, missing_sections)
        self._check_raises_section(node, doc, missing_sections)
        if not missing_sections:
            return
        self.violations.append(
            self.checker._v(
                "CODING-014",
                self.fname,
                node.lineno,
                f"'{node.name}()' docstring bölüm eksik: {', '.join(missing_sections)}",
                "Docstring'e eksik bölümleri ekleyin.",
                function=node.name,
            )
        )

    @staticmethod
    def _check_returns_section(
        node: Any, doc: str, missing_sections: List[str]
    ) -> None:
        if "Returns:" in doc or "Return:" in doc:
            return
        has_return_val = node.returns is not None or any(
            isinstance(c, ast.Return) and c.value is not None for c in ast.walk(node)
        )
        if has_return_val:
            missing_sections.append("Returns")

    @staticmethod
    def _check_raises_section(node: Any, doc: str, missing_sections: List[str]) -> None:
        if "Raises:" in doc:
            return
        has_raise = any(isinstance(child, ast.Raise) for child in ast.walk(node))
        if has_raise:
            missing_sections.append("Raises")


class _PlaceholderVisitor(ast.NodeVisitor):
    """Placeholder kod tespiti için AST gezgini (CODING-006)."""

    def __init__(
        self,
        checker: "AIStandardsChecker",
        violations: List[Violation],
        tree: ast.AST,
        fname: str,
    ) -> None:
        self.checker = checker
        self.violations = violations
        self.tree = tree
        self.fname = fname
        self.parent_map: Dict[int, ast.AST] = {}
        self._build_parent_map()

    def _build_parent_map(self) -> None:
        for p in ast.walk(self.tree):
            for c in ast.iter_child_nodes(p):
                self.parent_map[id(c)] = p

    def find_parent_name(self, node: ast.AST) -> str:
        for parent in ast.walk(self.tree):
            for child in ast.iter_child_nodes(parent):
                if child == node and isinstance(
                    parent, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
                ):
                    return parent.name
        return ""

    def check_node(self, node: ast.AST, kind: str, detail: str) -> None:
        func_name = self.find_parent_name(node)
        lineno = getattr(node, "lineno", 0)
        self.violations.append(
            self.checker._v(
                "CODING-006",
                self.fname,
                lineno,
                f"{kind} tespit edildi: {detail}",
                "Placeholder kodu gerçek implementasyonla değiştirin.",
                function=func_name,
            )
        )

    @staticmethod
    def is_abstract_method(parent_node: ast.AST) -> bool:
        if not isinstance(parent_node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return False
        for dec in getattr(parent_node, "decorator_list", []):
            if isinstance(dec, ast.Name) and dec.id == "abstractmethod":
                return True
            if isinstance(dec, ast.Attribute) and dec.attr == "abstractmethod":
                return True
        return False

    def visit_Pass(self, node: ast.Pass) -> None:
        allowed = False
        current = node
        func_ancestor = None
        while id(current) in self.parent_map:
            parent = self.parent_map[id(current)]
            if isinstance(parent, ast.ExceptHandler):
                allowed = True
                break
            if isinstance(
                parent, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
            ):
                func_ancestor = parent
                break
            current = parent

        if not allowed and func_ancestor is not None:
            doc = ast.get_docstring(func_ancestor)
            if doc and len(doc.strip()) >= 5:
                allowed = True
        if not allowed:
            self.check_node(node, "pass", "pass ifadesi")

    def visit_Expr(self, node: ast.Expr) -> None:
        if not (isinstance(node.value, ast.Constant) and node.value.value is Ellipsis):
            return
        allowed = False
        for parent_node in ast.walk(self.tree):
            for child in ast.iter_child_nodes(parent_node):
                if child == node and self.is_abstract_method(parent_node):
                    allowed = True
                    break
        if not allowed:
            self.check_node(node, "...", "Ellipsis placeholder")

    def visit_Raise(self, node: ast.Raise) -> None:
        if isinstance(node.exc, ast.Name) and node.exc.id == "NotImplementedError":
            self.check_node(
                node, "NotImplementedError", "NotImplementedError fırlatılıyor"
            )


class _CodeLineCollector(ast.NodeVisitor):
    """Yorum ve docstring olmayan kod satırlarının tespiti."""

    def __init__(self, code_line_indices: Set[int]) -> None:
        self.code_line_indices = code_line_indices

    def _add_lines(self, node: ast.AST) -> None:
        start = getattr(node, "lineno", 1)
        end = getattr(node, "end_lineno", start) + 1
        for lineno in range(start, end):
            self.code_line_indices.add(lineno)
        self.generic_visit(node)

    visit_FunctionDef = _add_lines
    visit_AsyncFunctionDef = _add_lines
    visit_ClassDef = _add_lines
    visit_Assign = _add_lines
    visit_AugAssign = _add_lines
    visit_AnnAssign = _add_lines
    visit_Expr = _add_lines
    visit_If = _add_lines
    visit_For = _add_lines
    visit_While = _add_lines
    visit_Try = _add_lines
    visit_Raise = _add_lines
    visit_Return = _add_lines
    visit_Import = _add_lines
    visit_ImportFrom = _add_lines
    visit_With = _add_lines
    visit_AsyncFor = _add_lines
    visit_AsyncWith = _add_lines
    visit_Global = _add_lines
    visit_Nonlocal = _add_lines
    visit_Assert = _add_lines


class _StringLineCollector(ast.NodeVisitor):
    """String literalleri ve rules tanımlarını tarayan AST gezgini."""

    def __init__(self, string_lines: Set[int], assign_nodes: Set[int]) -> None:
        self.string_lines = string_lines
        self.assign_nodes = assign_nodes

    def visit_Constant(self, node: ast.Constant) -> None:
        if not isinstance(node.value, str) or not hasattr(node, "lineno"):
            return
        if id(node) in self.assign_nodes:
            return
        start = node.lineno
        end = getattr(node, "end_lineno", node.lineno) + 1
        for sl in range(start, end):
            self.string_lines.add(sl)
        self.generic_visit(node)


# =============================================================================
# AIStandardsChecker — ai-coding-standards.md kontrolleri
# =============================================================================


class AIStandardsChecker:
    """ai-coding-standards.md kurallarına uygunluk denetleyicisi.

    14 kural kontrolü (CODING-001 manuel, CODING-002-014 otomatik).
    """

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_file(self, file_path: Path, source: str) -> List[Violation]:
        """Tek bir dosyadaki tüm AI standart ihlallerini döner."""
        violations: List[Violation] = []
        tree = _parse_ast_safe(source, str(file_path))
        if tree is None:
            return violations

        fname = str(file_path)

        violations.extend(self._check_placeholder(tree, source, fname))
        violations.extend(self._check_type_hints(tree, fname))
        violations.extend(self._check_docstrings(tree, fname))
        violations.extend(self._check_docstring_sections(tree, source, fname))
        violations.extend(self._check_magic_numbers(tree, source, fname))
        violations.extend(self._check_bare_except(tree, fname))
        violations.extend(self._check_async_sleep(tree, fname))
        violations.extend(self._check_function_length(tree, source, fname))
        violations.extend(self._check_param_count(tree, fname))
        violations.extend(self._check_nesting_depth(tree, fname))
        violations.extend(self._check_file_length(file_path, fname))

        return violations

    def check_circular_imports(self, project_dir: Path) -> List[Violation]:
        """Proje genelinde circular import kontrolü yapar (CODING-005)."""
        violations: List[Violation] = []
        try:
            from depgraph import DepGraph as DependencyGraph

            dg = DependencyGraph()
            dg.load()
            cycles = dg.find_cycles()
            for cycle in cycles:
                self._add_circular_import_violation(cycle, violations)
        except Exception:
            logger.debug(
                "DependencyGraph yuklenemedi, circular import kontrolu atlandi"
            )
        return violations

    def _add_circular_import_violation(
        self, cycle: List[str], violations: List[Violation]
    ) -> None:
        chain = " → ".join(cycle)
        rule_def = self._rules.get(
            "CODING-005",
            RuleDefinition(
                id="CODING-005",
                name="Circular import",
                severity="FAIL",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        violations.append(
            Violation(
                rule_id="CODING-005",
                rule_name=rule_def.name,
                severity="FAIL",
                file=cycle[0] if cycle else "",
                message=f"Circular import tespit edildi: {chain}",
                suggestion="Lazy import kullanın veya ortak arayüze çıkarın.",
            )
        )

    def _v(
        self,
        rule_id: str,
        file_path: str,
        line: int,
        message: str,
        suggestion: str = "",
        function: str = "",
    ) -> Violation:
        """Violation fabrika metodu."""
        rule = self._rules.get(
            rule_id,
            RuleDefinition(
                id=rule_id,
                name=rule_id,
                severity="WARN",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        return Violation(
            rule_id=rule_id,
            rule_name=rule.name,
            severity=rule.severity,
            file=file_path,
            line=line,
            function=function,
            message=message,
            suggestion=suggestion,
        )

    def _check_magic_numbers(
        self, tree: ast.AST, source: str, fname: str
    ) -> List[Violation]:
        violations: List[Violation] = []
        source_lines = source.splitlines()
        visitor = _MagicNumberVisitor(self, violations, source_lines, fname)
        visitor.visit(tree)
        return violations

    def _check_docstrings(self, tree: ast.AST, fname: str) -> List[Violation]:
        violations: List[Violation] = []
        visitor = _DocstringVisitor(self, violations, fname)
        visitor.visit(tree)
        return violations

    def _check_type_hints(self, tree: ast.AST, fname: str) -> List[Violation]:
        violations: List[Violation] = []
        visitor = _TypeHintVisitor(self, violations, fname)
        visitor.visit(tree)
        return violations

    def _check_docstring_sections(
        self, tree: ast.AST, source: str, fname: str
    ) -> List[Violation]:
        violations: List[Violation] = []
        visitor = _DocstringSectionVisitor(self, violations, fname)
        visitor.visit(tree)
        return violations

    def _check_placeholder(
        self, tree: ast.AST, source: str, fname: str
    ) -> List[Violation]:
        """Check for placeholder code patterns (pass, ..., NotImplementedError, TODO comments)."""
        violations: List[Violation] = []
        if (
            "/tests/" in fname
            or fname.endswith("test_")
            or "test_" in str(Path(fname).parent)
        ):
            return violations

        source_lines = source.splitlines()
        visitor = _PlaceholderVisitor(self, violations, tree, fname)
        visitor.visit(tree)

        todo_pattern = re.compile(r"#\s*(TODO|FIXME|HACK|XXX)\b", re.IGNORECASE)
        for i, line in enumerate(source_lines, 1):
            if todo_pattern.search(line):
                violations.append(
                    self._v(
                        "CODING-006",
                        fname,
                        i,
                        f"TODO/FIXME/HACK/XXX yorumu: {line.strip()}",
                        "Planlanan işi tamamlayın veya issue oluşturun.",
                    )
                )

        return violations

    def _check_bare_except(self, tree: ast.AST, fname: str) -> List[Violation]:
        """Bare except kullanımı tespiti (CODING-012)."""
        violations: List[Violation] = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.ExceptHandler) or node.type is not None:
                continue
            violations.append(
                self._v(
                    "CODING-012",
                    fname,
                    node.lineno,
                    "Çıklak except (bare except) tespit edildi",
                    "Belirli bir Exception sınıfı belirtin (örn: except Exception:)",
                )
            )
        return violations

    def _check_async_sleep(self, tree: ast.AST, fname: str) -> List[Violation]:
        """Async fonksiyon içinde senkron time.sleep() tespiti (CODING-013)."""
        violations: List[Violation] = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.AsyncFunctionDef):
                continue
            self._check_async_sleep_in_func(node, fname, violations)
        return violations

    def _check_async_sleep_in_func(
        self, node: ast.AsyncFunctionDef, fname: str, violations: List[Violation]
    ) -> None:
        for child in ast.walk(node):
            if not isinstance(child, ast.Call) or not self._is_time_sleep(child.func):
                continue
            violations.append(
                self._v(
                    "CODING-013",
                    fname,
                    child.lineno,
                    "Async fonksiyon içinde senkron time.sleep() kullanıldı",
                    "asyncio.sleep() kullanın.",
                    function=node.name,
                )
            )

    @staticmethod
    def _is_time_sleep(func_node: ast.AST) -> bool:
        if isinstance(func_node, ast.Attribute) and func_node.attr == "sleep":
            if isinstance(func_node.value, ast.Name) and func_node.value.id == "time":
                return True
        if isinstance(func_node, ast.Name) and func_node.id == "sleep":
            return True
        return False

    def _check_function_length(
        self, tree: ast.AST, source: str, fname: str
    ) -> List[Violation]:
        """Fonksiyon uzunluğu kontrolü (CODING-008)."""
        violations: List[Violation] = []
        source_lines = source.splitlines()
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            start = node.lineno
            end = getattr(node, "end_lineno", len(source_lines))
            length = end - start + 1
            if length > 50:
                violations.append(
                    self._v(
                        "CODING-008",
                        fname,
                        start,
                        f"Fonksiyon uzunluğu limit aşımı: {length} satır (Max: 50)",
                        "Fonksiyonu daha küçük yardımcı fonksiyonlara bölün.",
                        function=node.name,
                    )
                )
        return violations

    def _check_param_count(self, tree: ast.AST, fname: str) -> List[Violation]:
        """Parametre sayısı kontrolü (CODING-009)."""
        violations: List[Violation] = []
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            args_count = len(node.args.args)
            if args_count > 5:
                violations.append(
                    self._v(
                        "CODING-009",
                        fname,
                        node.lineno,
                        f"Parametre sayısı limit aşımı: {args_count} (Max: 5)",
                        "Parametreleri bir dataclass veya dict altında birleştirin.",
                        function=node.name,
                    )
                )
        return violations

    def _check_nesting_depth(self, tree: ast.AST, fname: str) -> List[Violation]:
        """Kod derinliği (nesting depth) tespiti (CODING-010)."""
        violations: List[Violation] = []
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            max_depth = self._get_max_nesting_depth(node)
            if max_depth > 3:
                violations.append(
                    self._v(
                        "CODING-010",
                        fname,
                        node.lineno,
                        f"Nesting depth limit aşımı: {max_depth} (Max: 3)",
                        "Erken return (guard clause) kullanarak girintiyi azaltın.",
                        function=node.name,
                    )
                )
        return violations

    def _get_max_nesting_depth(self, node: ast.AST) -> int:
        nesting_types = (
            ast.If,
            ast.For,
            ast.While,
            ast.Try,
            ast.With,
            ast.AsyncFor,
            ast.AsyncWith,
        )
        max_depth = 0

        def walk_depth(current_node: ast.AST, current_depth: int) -> None:
            nonlocal max_depth
            max_depth = max(max_depth, current_depth)
            for child in ast.iter_child_nodes(current_node):
                next_depth = (
                    current_depth + 1
                    if isinstance(child, nesting_types)
                    else current_depth
                )
                walk_depth(child, next_depth)

        walk_depth(node, 0)
        return max_depth

    def _check_file_length(self, file_path: Path, fname: str) -> List[Violation]:
        """Dosya uzunluğu kontrolü (CODING-011)."""
        violations: List[Violation] = []
        source = _read_file_safe(file_path)
        if source is None:
            return violations
        line_count = len(source.splitlines())
        if line_count > 500:
            violations.append(
                self._v(
                    "CODING-011",
                    fname,
                    1,
                    f"Dosya uzunluğu limit aşımı: {line_count} satır (Max: 500)",
                    "Modülü daha küçük alt modüllere bölün.",
                )
            )
        return violations


# =============================================================================
# TestStandardsChecker — test_standards.md kontrolleri
# =============================================================================


class TestStandardsChecker:
    """test_standards.md kurallarına uygunluk denetleyicisi."""

    __test__ = False  # pytest: bu sınıf test sınıfı değil

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_all(self, project_dir: Path) -> List[Violation]:
        """Tüm test standart ihlallerini döner."""
        violations: List[Violation] = []
        violations.extend(self._check_module_mapping(project_dir))
        violations.extend(self._check_test_naming(project_dir))
        violations.extend(self._check_aaa_pattern(project_dir))
        return violations

    def _v(
        self,
        rule_id: str,
        file_path: str,
        line: int,
        message: str,
        suggestion: str = "",
        function: str = "",
    ) -> Violation:
        rule = self._rules.get(
            rule_id,
            RuleDefinition(
                id=rule_id,
                name=rule_id,
                severity="WARN",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        return Violation(
            rule_id=rule_id,
            rule_name=rule.name,
            severity=rule.severity,
            file=file_path,
            line=line,
            function=function,
            message=message,
            suggestion=suggestion,
        )

    def _check_module_mapping(self, project_dir: Path) -> List[Violation]:
        """Module mapping kontrolü (TEST-004)."""
        violations: List[Violation] = []
        tests_dir = project_dir / "tests"
        if not tests_dir.exists():
            return violations

        test_files = {
            f.stem.replace("test_", ""): f for f in tests_dir.glob("test_*.py")
        }
        py_files = _get_project_python_files(project_dir)
        src_modules = {
            f.stem for f in py_files if f.parent != tests_dir and f.stem != "__init__"
        }

        for mod in sorted(src_modules):
            self._check_single_module_mapping(project_dir, mod, test_files, violations)
        return violations

    def _check_single_module_mapping(
        self, project_dir: Path, mod: str, test_files: dict, violations: List[Violation]
    ) -> None:
        if mod in test_files or mod.startswith("test_"):
            return
        mod_path = project_dir / f"{mod}.py"
        violations.append(
            self._v(
                "TEST-004",
                str(mod_path),
                0,
                f"'{mod}.py' için test dosyası bulunamadı: tests/test_{mod}.py",
                "Test dosyası oluşturun.",
            )
        )

    def _check_test_naming(self, project_dir: Path) -> List[Violation]:
        """Test isimlendirme kuralları kontrolü (TEST-002)."""
        violations: List[Violation] = []
        tests_dir = project_dir / "tests"
        if not tests_dir.exists():
            return violations

        naming_pattern = re.compile(r"^test_")
        for test_file in tests_dir.glob("test_*.py"):
            self._check_file_test_naming(test_file, naming_pattern, violations)
        return violations

    def _check_file_test_naming(
        self, test_file: Path, naming_pattern: re.Pattern, violations: List[Violation]
    ) -> None:
        source = _read_file_safe(test_file)
        if source is None:
            return
        tree = _parse_ast_safe(source, str(test_file))
        if tree is None:
            return
        for node in ast.walk(tree):
            self._check_node_test_naming(test_file, node, naming_pattern, violations)

    def _check_node_test_naming(
        self,
        test_file: Path,
        node: ast.AST,
        naming_pattern: re.Pattern,
        violations: List[Violation],
    ) -> None:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return
        if naming_pattern.match(node.name):
            return
        violations.append(
            self._v(
                "TEST-002",
                str(test_file),
                node.lineno,
                f"Test fonksiyonu '{node.name}()' 'test_' ile başlamıyor",
                "İsmi test_ ile başlatın: test_<fonk>_<durum>_<beklenti>",
                function=node.name,
            )
        )

    def _check_aaa_pattern(self, project_dir: Path) -> List[Violation]:
        """AAA şablonu kontrolü (TEST-003)."""
        violations: List[Violation] = []
        tests_dir = project_dir / "tests"
        if not tests_dir.exists():
            return violations

        patterns = (
            re.compile(r"(# ARRANGE|# Arrange|# arrange)"),
            re.compile(r"(# ACT|# Act|# act)"),
            re.compile(r"(# ASSERT|# Assert|# assert)"),
        )

        for test_file in tests_dir.glob("test_*.py"):
            self._check_file_aaa_patterns(test_file, patterns, violations)
        return violations

    def _check_file_aaa_patterns(
        self,
        test_file: Path,
        patterns: Tuple[re.Pattern, re.Pattern, re.Pattern],
        violations: List[Violation],
    ) -> None:
        source = _read_file_safe(test_file)
        if source is None:
            return
        lines = source.splitlines()
        tree = _parse_ast_safe(source, str(test_file))
        if tree is None:
            return
        for node in ast.walk(tree):
            self._check_node_aaa_pattern(test_file, node, lines, patterns, violations)

    def _check_node_aaa_pattern(
        self,
        test_file: Path,
        node: ast.AST,
        lines: List[str],
        patterns: Tuple[re.Pattern, re.Pattern, re.Pattern],
        violations: List[Violation],
    ) -> None:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return
        if not node.name.startswith("test_"):
            return
        if not hasattr(node, "end_lineno") or node.end_lineno is None:
            return

        body_lines = lines[node.lineno - 1 : node.end_lineno]
        body_text = "\n".join(body_lines)
        arrange_pattern, act_pattern, assert_pattern = patterns
        has_arrange = bool(arrange_pattern.search(body_text))
        has_act = bool(act_pattern.search(body_text))
        has_assert = bool(assert_pattern.search(body_text))
        if has_arrange and has_act and has_assert:
            return

        violations.append(
            self._v(
                "TEST-003",
                str(test_file),
                node.lineno,
                f"Test '{node.name}()' AAA pattern yorumları eksik: "
                f"ARRANGE={'✓' if has_arrange else '✗'} "
                f"ACT={'✓' if has_act else '✗'} "
                f"ASSERT={'✓' if has_assert else '✗'}",
                "# ARRANGE / # ACT / # ASSERT yorumlarını ekleyin.",
                function=node.name,
            )
        )


# =============================================================================
# ReviewProtocolChecker — code-review-protocol.md kontrolleri
# =============================================================================


class ReviewProtocolChecker:
    """code-review-protocol.md kurallarına uygunluk denetleyicisi."""

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_all(self, project_dir: Path) -> List[Violation]:
        """Tüm review protokol ihlallerini döner."""
        violations: List[Violation] = []
        violations.extend(self._check_config_attr(project_dir))
        return violations

    def _v(
        self,
        rule_id: str,
        file_path: str,
        line: int,
        message: str,
        suggestion: str = "",
        function: str = "",
    ) -> Violation:
        rule = self._rules.get(
            rule_id,
            RuleDefinition(
                id=rule_id,
                name=rule_id,
                severity="WARN",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        return Violation(
            rule_id=rule_id,
            rule_name=rule.name,
            severity=rule.severity,
            file=file_path,
            line=line,
            function=function,
            message=message,
            suggestion=suggestion,
        )

    def _check_config_attr(self, project_dir: Path) -> List[Violation]:
        """config.py'deki dataclass alanlarını tarar, kullanımla karşılaştırır (REVIEW-001)."""
        violations: List[Violation] = []
        config_path = project_dir / "config.py"
        if not config_path.exists():
            return violations
        source = _read_file_safe(config_path)
        if source is None:
            return violations
        tree = _parse_ast_safe(source, str(config_path))
        if tree is None:
            return violations

        config_fields = self._collect_config_fields(tree)
        cfg_access_pattern = re.compile(r"cfg\.(\w+)")
        py_files = _get_project_python_files(project_dir)

        for py_file in py_files:
            self._check_file_config_attrs(
                py_file, cfg_access_pattern, config_fields, violations
            )
        return violations

    def _check_file_config_attrs(
        self,
        py_file: Path,
        cfg_access_pattern: re.Pattern,
        config_fields: Dict[str, Set[str]],
        violations: List[Violation],
    ) -> None:
        if py_file.name == "config.py":
            return
        source = _read_file_safe(py_file)
        if source is None:
            return
        for i, line in enumerate(source.splitlines(), 1):
            self._check_line_config_attrs(
                py_file, i, line, cfg_access_pattern, config_fields, violations
            )

    def _check_line_config_attrs(
        self,
        py_file: Path,
        line_num: int,
        line: str,
        cfg_access_pattern: re.Pattern,
        config_fields: Dict[str, Set[str]],
        violations: List[Violation],
    ) -> None:
        for match in cfg_access_pattern.finditer(line):
            attr_name = match.group(1)
            if attr_name == "get_config" or attr_name.startswith("_"):
                continue
            found = any(attr_name in fields for fields in config_fields.values())
            if not found:
                violations.append(
                    self._v(
                        "REVIEW-001",
                        str(py_file),
                        line_num,
                        f"cfg.{attr_name} — config.py'de tanımlı değil",
                        "Config sınıfını kontrol edin, doğru attribute adını kullanın.",
                    )
                )

    @staticmethod
    def _collect_config_fields(tree: ast.AST) -> Dict[str, Set[str]]:
        """AST'den Config siniflarinin alanlarini topla."""
        config_fields: Dict[str, Set[str]] = {}
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            if not node.name.endswith("Config"):
                continue
            fields = _ConfigFieldCollector.collect(node)
            config_fields[node.name] = fields
        return config_fields


# =============================================================================
# Helper for Config Field Collection
# =============================================================================


class _ConfigFieldCollector:
    """Config sinifindan alan isimlerini toplayan AST visitor."""

    @staticmethod
    def collect(class_node: ast.ClassDef) -> Set[str]:
        fields: Set[str] = set()
        for item in class_node.body:
            if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
                fields.add(item.target.id)
            elif isinstance(item, ast.Assign):
                _ConfigFieldCollector._collect_assign_targets(item, fields)
            elif isinstance(item, ast.FunctionDef) and item.name == "__init__":
                _ConfigFieldCollector._collect_init_fields(item, fields)
        return fields

    @staticmethod
    def _collect_assign_targets(node: ast.Assign, fields: Set[str]) -> None:
        for target in node.targets:
            if isinstance(target, ast.Name):
                fields.add(target.id)

    @staticmethod
    def _collect_init_fields(node: ast.FunctionDef, fields: Set[str]) -> None:
        for stmt in node.body:
            if not isinstance(stmt, ast.Assign):
                continue
            _ConfigFieldCollector._add_attr_targets(stmt, fields)

    @staticmethod
    def _add_attr_targets(node: ast.Assign, fields: Set[str]) -> None:
        for target in node.targets:
            if isinstance(target, ast.Attribute):
                fields.add(target.attr)


# =============================================================================
# DeviationChecker — code-review-protocol.md §8 İstisna Süreci
# =============================================================================


class DeviationChecker:
    """DEVIATION yorum formatı ve onaysız ihlal kontrolü."""

    DEVIATION_PATTERN = re.compile(r"#\s*DEVIATION:\s*(\S+)")  # KURAL ID
    DEVIATION_FIELDS = {
        "Sebep": re.compile(r"#\s*Sebep:\s*(.+)"),
        "Alternatif": re.compile(r"#\s*Alternatif:\s*(.+)"),
        "Onay": re.compile(r"#\s*Onay:\s*(.+)\s*,\s*(\d{4}-\d{2}-\d{2})"),
    }

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def collect_deviations(self, project_dir: Path) -> Dict[str, List[Dict[str, Any]]]:
        """Projedeki tüm DEVIATION yorumlarını toplar.

        Returns:
            {kural_id: [{file, line, reason, alternative, approver, date, is_valid}, ...]}
        """
        deviations: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        py_files = _get_project_python_files(project_dir)
        for py_file in py_files:
            self._collect_file_deviations(py_file, deviations)
        return dict(deviations)

    def _collect_file_deviations(
        self, py_file: Path, deviations: Dict[str, List[Dict[str, Any]]]
    ) -> None:
        source = _read_file_safe(py_file)
        if source is None:
            return
        lines = source.splitlines()
        for i, line in enumerate(lines):
            match = self.DEVIATION_PATTERN.search(line)
            if not match:
                continue
            rule_id = match.group(1)
            entry = {
                "file": str(py_file),
                "line": i + 1,
                "reason": "",
                "alternative": "",
                "approver": "",
                "date": "",
                "is_valid": True,
                "errors": [],
            }
            self._parse_deviation_details(lines, i, entry)
            deviations[rule_id].append(entry)

    def _parse_deviation_details(
        self, lines: List[str], line_index: int, entry: Dict[str, Any]
    ) -> None:
        for j in range(line_index + 1, min(line_index + 8, len(lines))):
            self._match_deviation_fields(lines[j], entry)

    def _match_deviation_fields(self, line: str, entry: Dict[str, Any]) -> None:
        for field_name, field_pattern in self.DEVIATION_FIELDS.items():
            fm = field_pattern.search(line)
            if not fm:
                continue
            if field_name == "Onay":
                entry["approver"] = fm.group(1).strip()
                entry["date"] = fm.group(2)
            else:
                entry[field_name.lower()] = fm.group(1).strip()

    def check_format(self, project_dir: Path) -> List[Violation]:
        """DEVIATION yorumlarının format geçerliliğini kontrol eder (DEVIATION-002)."""
        violations: List[Violation] = []
        py_files = _get_project_python_files(project_dir)
        for py_file in py_files:
            self._check_file_deviation_format(py_file, violations)
        return violations

    def _check_file_deviation_format(
        self, py_file: Path, violations: List[Violation]
    ) -> None:
        source = _read_file_safe(py_file)
        if source is None:
            return
        lines = source.splitlines()
        for i, line in enumerate(lines):
            match = self.DEVIATION_PATTERN.search(line)
            if not match:
                continue
            rule_id = match.group(1)
            self._verify_deviation_fields(py_file, i, rule_id, lines, violations)

    def _verify_deviation_fields(
        self,
        py_file: Path,
        index: int,
        rule_id: str,
        lines: List[str],
        violations: List[Violation],
    ) -> None:
        missing = []
        for field_name, field_pattern in self.DEVIATION_FIELDS.items():
            if not self._find_field_in_block(index, field_pattern, lines):
                missing.append(field_name)
        if not missing:
            return
        rule_def = self._rules.get(
            "DEVIATION-002",
            RuleDefinition(
                id="DEVIATION-002",
                name="Eksik DEVIATION formatı",
                severity="WARN",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        violations.append(
            Violation(
                rule_id="DEVIATION-002",
                rule_name=rule_def.name,
                severity="WARN",
                file=str(py_file),
                line=index + 1,
                message=f"DEVIATION eksik alan: {', '.join(missing)} (Kural: {rule_id})",
                suggestion="Sebep, Alternatif, Onay alanlarını ekleyin.",
            )
        )

    @staticmethod
    def _find_field_in_block(
        start_index: int, field_pattern: re.Pattern, lines: List[str]
    ) -> bool:
        for j in range(start_index, min(start_index + 8, len(lines))):
            if field_pattern.search(lines[j]):
                return True
        return False

    def check_unapproved(
        self, violations: List[Violation], project_dir: Path
    ) -> List[Violation]:
        """Onaysız ihlal kontrolü (DEVIATION-001)."""
        deviation_ids = self.collect_deviations(project_dir)
        unapproved = []
        for v in violations:
            if v.rule_id in deviation_ids:
                v.deviation = True
            elif v.severity == "FAIL":
                self._add_unapproved_violation(v, unapproved)
        return unapproved

    def _add_unapproved_violation(
        self, v: Violation, unapproved: List[Violation]
    ) -> None:
        rule_def = self._rules.get(
            "DEVIATION-001",
            RuleDefinition(
                id="DEVIATION-001",
                name="Onaysız kural ihlali",
                severity="FAIL",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        unapproved.append(
            Violation(
                rule_id="DEVIATION-001",
                rule_name=rule_def.name,
                severity="FAIL",
                file=v.file,
                line=v.line,
                function=v.function,
                message=f"Onaysız ihlal: {v.rule_id} — {v.message}",
                suggestion="DEVIATION yorumu ekleyin veya ihlali düzeltin.",
            )
        )


# =============================================================================
# SecurityChecker — SEC-001, SEC-002, SEC-003
# =============================================================================


class SecurityChecker:
    """Güvenlik kuralları denetleyicisi (PII, injection, hardcoded secret)."""

    PII_PATTERNS = [
        re.compile(
            r"(?:password|passwd|secret|token|api[_-]?key|access[_-]?key|auth[_-]?token)\s*[:=]\s*['\"][^'\"]+['\"]",
            re.IGNORECASE,
        ),
    ]

    INJECTION_PATTERNS = [
        re.compile(r"os\.system\s*\(\s*f['\"].*\{", re.IGNORECASE),
        re.compile(
            r"subprocess\.(?:call|Popen|run|check_output)\s*\(\s*f['\"].*\{",
            re.IGNORECASE,
        ),
        re.compile(r"\beval\s*\(\s*", re.IGNORECASE),
        re.compile(r"\bexec\s*\(\s*", re.IGNORECASE),
        re.compile(r"__import__\s*\(\s*f['\"]", re.IGNORECASE),
    ]

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_file(self, file_path: Path, source: str) -> List[Violation]:
        """Tek bir dosyadaki güvenlik ihlallerini döner."""
        violations: List[Violation] = []
        fname = str(file_path)

        # Test dosyalarını atla (test verileri false positive oluşturur)
        if (
            "/tests/" in fname
            or fname.endswith("test_")
            or "test_" in str(file_path.parent)
        ):
            return violations

        tree = _parse_ast_safe(source, fname)
        if tree is None:
            return violations

        source_lines = source.splitlines()
        code_line_indices: Set[int] = set()

        collector = _CodeLineCollector(code_line_indices)
        collector.visit(tree)

        string_lines: Set[int] = set()
        assign_nodes = self._collect_assign_nodes(tree)

        str_collector = _StringLineCollector(string_lines, assign_nodes)
        str_collector.visit(tree)

        for i, line in enumerate(source_lines, 1):
            self._check_security_line(
                fname, i, line, code_line_indices, string_lines, violations
            )

        return violations

    @staticmethod
    def _collect_assign_nodes(tree: ast.AST) -> Set[int]:
        assign_nodes: Set[int] = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                assign_nodes.add(id(node))
                for child in ast.walk(node):
                    assign_nodes.add(id(child))
        return assign_nodes

    def _check_security_line(
        self,
        fname: str,
        line_idx: int,
        line: str,
        code_line_indices: Set[int],
        string_lines: Set[int],
        violations: List[Violation],
    ) -> None:
        if line_idx not in code_line_indices:
            return
        stripped = line.strip()
        if stripped.startswith("#") and not stripped.startswith("#!"):
            return
        if line_idx in string_lines:
            return

        self._check_hardcoded_secrets(fname, line_idx, line, violations)
        self._check_injection_risk(fname, line_idx, line, violations)
        self._check_pii_leak(fname, line_idx, line, violations)

    def _check_hardcoded_secrets(
        self, fname: str, line_idx: int, line: str, violations: List[Violation]
    ) -> None:
        for pattern in self.PII_PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            matched_text = match.group(0)
            non_secret_values = (
                "not-needed",
                "placeholder",
                "test",
                "example",
                "your-api-key",
                "changeme",
                "none",
                "empty",
            )
            if any(v in matched_text.lower() for v in non_secret_values):
                continue
            if any(kw in line.lower() for kw in ("pattern", "hardcoded", "tespit")):
                continue
            violations.append(
                self._v(
                    "SEC-003",
                    fname,
                    line_idx,
                    f"Hardcoded secret tespit edildi: {line.strip()[:80]}",
                    "Ortam değişkeni (env) veya secrets manager kullanın.",
                )
            )

    def _check_injection_risk(
        self, fname: str, line_idx: int, line: str, violations: List[Violation]
    ) -> None:
        for pattern in self.INJECTION_PATTERNS:
            if pattern.search(line):
                violations.append(
                    self._v(
                        "SEC-002",
                        fname,
                        line_idx,
                        f"Injection riski: {line.strip()[:80]}",
                        "Kullanıcı girdisini güvenli şekilde işleyin.",
                    )
                )

    def _check_pii_leak(
        self, fname: str, line_idx: int, line: str, violations: List[Violation]
    ) -> None:
        if re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", line):
            if "example" in line.lower() or "test@" in line.lower():
                return
            violations.append(
                self._v(
                    "SEC-001",
                    fname,
                    line_idx,
                    f"Potansiyel e-posta adresi: {line.strip()[:80]}",
                    "E-posta adresini kaldırın veya mock/test verisi kullanın.",
                )
            )

    def _v(
        self,
        rule_id: str,
        file_path: str,
        line: int,
        message: str,
        suggestion: str = "",
        function: str = "",
    ) -> Violation:
        rule = self._rules.get(
            rule_id,
            RuleDefinition(
                id=rule_id,
                name=rule_id,
                severity="WARN",
                source_doc="",
                source_section="",
                description="",
                check="",
                automatable=True,
            ),
        )
        return Violation(
            rule_id=rule_id,
            rule_name=rule.name,
            severity=rule.severity,
            file=file_path,
            line=line,
            function=function,
            message=message,
            suggestion=suggestion,
        )


# =============================================================================
# StandardsChecker — Ana Birleştirici Sınıf
# =============================================================================


class StandardsChecker:
    """Tüm coding rules uygunluk denetimini birleştirir.

    Kullanim:
        checker = StandardsChecker()
        violations = checker.check_all()
        summary = checker.summary()
        print(checker.score())
    """

    def __init__(self, project_dir: Optional[Path] = None) -> None:
        self._project_dir = project_dir or Path(__file__).parent
        self._rules: Dict[str, RuleDefinition] = _load_rules_schema()
        self._scoring = _load_scoring_schema()
        self._ai_checker = AIStandardsChecker(self._rules)
        self._test_checker = TestStandardsChecker(self._rules)
        self._review_checker = ReviewProtocolChecker(self._rules)
        self._deviation_checker = DeviationChecker(self._rules)
        self._sec_checker = SecurityChecker(self._rules)
        self._violations: List[Violation] = []

    def check_all(self, project_dir: Optional[Path] = None) -> List[Violation]:
        """Tüm proje dosyalarını tarar, tüm ihlalleri döner."""
        proj_dir = project_dir or self._project_dir
        all_violations: List[Violation] = []

        # AI Standards — dosya bazlı tarama
        py_files = _get_project_python_files(proj_dir)
        for py_file in py_files:
            source = _read_file_safe(py_file)
            if source is None:
                continue
            all_violations.extend(self._ai_checker.check_file(py_file, source))
            all_violations.extend(self._sec_checker.check_file(py_file, source))

        # Circular import — proje geneli
        all_violations.extend(self._ai_checker.check_circular_imports(proj_dir))

        # Test standards — test dizini taraması
        all_violations.extend(self._test_checker.check_all(proj_dir))

        # Review protocol
        all_violations.extend(self._review_checker.check_all(proj_dir))

        # Deviation format
        all_violations.extend(self._deviation_checker.check_format(proj_dir))

        # Unapproved violations
        all_violations.extend(
            self._deviation_checker.check_unapproved(all_violations, proj_dir)
        )

        self._violations = all_violations
        return all_violations

    def violations_by_id(self) -> Dict[str, List[Violation]]:
        """İhlalleri kural ID'sine göre gruplar."""
        result: Dict[str, List[Violation]] = defaultdict(list)
        for v in self._violations:
            result[v.rule_id].append(v)
        return dict(result)

    def violations_by_severity(self) -> Dict[str, List[Violation]]:
        """İhlalleri önem seviyesine göre gruplar."""
        result: Dict[str, List[Violation]] = defaultdict(list)
        for v in self._violations:
            result[v.severity].append(v)
        return dict(result)

    def score(self) -> int:
        """0-100 arası uygunluk skoru hesaplar (kural-bazlı)."""
        fail_deduction = self._scoring.get("fail_deduction", 8)
        warn_deduction = self._scoring.get("warn_deduction", 3)
        info_deduction = self._scoring.get("info_deduction", 1)

        by_id = self.violations_by_id()
        automatable = {rid: r for rid, r in self._rules.items() if r.automatable}
        if not automatable:
            return 100

        rule_scores = []
        for rid in automatable:
            violations = by_id.get(rid, [])
            real_violations = [v for v in violations if not v.deviation]
            if not real_violations:
                rule_scores.append(100)
                continue
            sev = automatable[rid].severity
            deduction_per = {
                "FAIL": fail_deduction,
                "WARN": warn_deduction,
                "INFO": info_deduction,
            }.get(sev, 1)
            raw_deduction = len(real_violations) * deduction_per
            capped = min(raw_deduction, 30)
            rule_scores.append(max(0, 100 - capped))

        return int(sum(rule_scores) / len(rule_scores))

    def grade(self) -> str:
        """Skora göre harf notu döner."""
        thresholds = self._scoring.get(
            "grade_thresholds", {"A": 90, "B": 80, "C": 65, "D": 50}
        )
        s = self.score()
        if s >= thresholds.get("A", 90):
            return "A"
        elif s >= thresholds.get("B", 80):
            return "B"
        elif s >= thresholds.get("C", 65):
            return "C"
        elif s >= thresholds.get("D", 50):
            return "D"
        return "F"

    def summary(self) -> Dict[str, Any]:
        """Özet rapor döner."""
        by_sev = self.violations_by_severity()
        by_id = self.violations_by_id()
        return {
            "total_violations": len(self._violations),
            "total_rules_checked": len(
                [r for r in self._rules.values() if r.automatable]
            ),
            "by_severity": {
                "FAIL": len(by_sev.get("FAIL", [])),
                "WARN": len(by_sev.get("WARN", [])),
                "INFO": len(by_sev.get("INFO", [])),
            },
            "by_rule": {rid: len(vlist) for rid, vlist in sorted(by_id.items())},
            "score": self.score(),
            "grade": self.grade(),
            "top_violations": sorted(
                self._violations,
                key=lambda v: (
                    0 if v.severity == "FAIL" else 1 if v.severity == "WARN" else 2,
                    v.file,
                    v.line,
                ),
            )[:20],
        }

    def report_json(self) -> str:
        """JSON formatında tam rapor döner."""
        return json.dumps(
            {
                "summary": self.summary(),
                "violations": [asdict(v) for v in self._violations],
            },
            indent=2,
            ensure_ascii=False,
        )
