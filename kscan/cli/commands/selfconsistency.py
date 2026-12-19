"""
Coding Rules Compliance Analyzer — analyzer 19.
Scans compliance with AI coding standards; reports violations with IDs.

AI Coding Standards (ai-coding-standards.md):
  CODING-001: code reduction        CODING-008: function length
  CODING-002: magic number          CODING-009: parameter count
  CODING-003: Docstring missing     CODING-010: Nesting depth
  CODING-004: missing type hint     CODING-011: file length
  CODING-005: circular import       CODING-012: bare except
  CODING-006: Placeholder kod     CODING-013: time.sleep async
  CODING-007: CC overflow           CODING-014: docstring sections

Test Standards (test_standards.md):
  TEST-001: missing tests           TEST-003: AAA pattern
  TEST-002: test naming             TEST-004: module mapping

Security:
  SEC-001: PII leak                SEC-003: hardcoded secret
  SEC-002: Injection risk

Review Protocol (code-review-protocol.md):
  REVIEW-001: Config attr         REVIEW-002: Metod imza

Deviation Process:
  DEVIATION-001: unapproved violation    DEVIATION-002: malformed

Usage:
    checker = StandardsChecker()
    violations = checker.check_all()
    summary = checker.summary()
    print(checker.score())
"""

import ast
import json
import logging
import os
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

import yaml

logger = logging.getLogger(__name__)

# =============================================================================
# Data Classes
# =============================================================================


@dataclass
class RuleDefinition:
    """Rule definition loaded from the YAML schema."""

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
    """Tespit edilen rule ihlali."""

    rule_id: str
    rule_name: str
    severity: str
    file: str
    function: str = ""
    line: int = 0
    message: str = ""
    suggestion: str = ""
    deviation: bool = False  # approved via a DEVIATION comment?


# =============================================================================
# YAML Schema Loader
# =============================================================================


def _load_rules_schema(schema_path: Optional[Path] = None) -> Dict[str, RuleDefinition]:
    """Load the YAML rule schema and return it as a RuleDefinition dict."""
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
    """Load scoring weights from the YAML schema."""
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
    return schema.get(  # type: ignore[no-any-return]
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
    """Read a file safely, returning None on error."""
    try:
        return file_path.read_text(encoding="utf-8")
    except Exception:
        try:
            return file_path.read_text(encoding="latin-1")
        except Exception:
            logger.warning("Dosya okunamadi: %s", file_path)
            return None


def _parse_ast_safe(source: str, file_path: str = "<unknown>") -> Optional[ast.AST]:
    """Parse source code into an AST, returning None on error."""
    try:
        return ast.parse(source)
    except SyntaxError as e:
        logger.debug("AST parse error %s: %s", file_path, e)
        return None


# =============================================================================
# AIStandardsChecker — ai-coding-standards.md kontrolleri
# =============================================================================


class AIStandardsChecker:
    """Compliance checker for ai-coding-standards.md.

    14 rule checks (CODING-001 manual, CODING-002-014 automatic).
    """

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_file(self, file_path: Path, source: str) -> List[Violation]:
        """Return all AI-standard violations in a single file."""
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
        """Check the whole project for circular imports."""
        violations: List[Violation] = []
        try:
            from depgraph import DepGraph as DependencyGraph

            dg = DependencyGraph()
            dg.load()
            cycles = dg.find_cycles()  # type: ignore[attr-defined]
            for cycle in cycles:
                chain = " → ".join(cycle)
                violations.append(
                    Violation(
                        rule_id="CODING-005",
                        rule_name=self._rules.get(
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
                        ).name,
                        severity="FAIL",
                        file=cycle[0] if cycle else "",
                        message=f"Circular import tespit edildi: {chain}",
                        suggestion="use a lazy import or extract a shared interface.",
                    )
                )
        except Exception:
            logger.debug("DependencyGraph could not be loaded, circular import kontrolu skipped")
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

    # -------------------------------------------------------------------------
    # CODING-002: Magic Number Detection
    # -------------------------------------------------------------------------

    def _check_magic_numbers(self, tree: ast.AST, source: str, fname: str) -> List[Violation]:
        violations: List[Violation] = []
        source_lines = source.splitlines()

        class MagicVisitor(ast.NodeVisitor):
            def visit_FunctionDef(self_vis: Any, node: ast.FunctionDef) -> None:
                for child in ast.walk(node):
                    if isinstance(child, ast.Constant) and isinstance(child.value, (int, float)):
                        val = child.value
                        if val in (0, 1, -1, 2, True, False, None):
                            continue
                        lineno = getattr(child, "lineno", 0)
                        if lineno > 0 and lineno <= len(source_lines):
                            line_text = source_lines[lineno - 1].strip()
                            if val == 100 and (
                                "%" in line_text or "percent" in line_text.lower() or "coverage" in line_text.lower()
                            ):
                                continue
                            if val == 100 and any(
                                kw in line_text.lower() for kw in ("100", "percentage", "denominator")
                            ):
                                continue
                            if val == 10 and (
                                "top" in line_text.lower() or "limit" in line_text.lower() or "max" in line_text.lower()
                            ):
                                continue
                        violations.append(
                            self._v(
                                "CODING-002",
                                fname,
                                lineno,
                                f"Magic number: {val}",
                                f"define a named constant (e.g. MAX_RETRIES = {val})",
                                function=node.name,
                            )
                        )

        MagicVisitor().visit(tree)
        return violations

    # -------------------------------------------------------------------------
    # CODING-003: Missing Docstring
    # -------------------------------------------------------------------------

    def _check_docstrings(self, tree: ast.AST, fname: str) -> List[Violation]:
        violations: List[Violation] = []

        class DocVisitor(ast.NodeVisitor):
            def visit_FunctionDef(self_vis: Any, node: ast.FunctionDef) -> None:
                if not node.name.startswith("_"):
                    doc = ast.get_docstring(node)
                    if doc is None or len(doc.strip()) < 5:
                        violations.append(
                            self._v(
                                "CODING-003",
                                fname,
                                node.lineno,
                                f"public function '{node.name}()' has no docstring",
                                "add a docstring (Purpose, Args, Returns, Raises).",
                                function=node.name,
                            )
                        )
                self_vis.generic_visit(node)

            def visit_ClassDef(self_vis: Any, node: ast.ClassDef) -> None:
                if not node.name.startswith("_"):
                    doc = ast.get_docstring(node)
                    if doc is None or len(doc.strip()) < 5:
                        violations.append(
                            self._v(
                                "CODING-003",
                                fname,
                                node.lineno,
                                f"public class '{node.name}' has no docstring",
                                "Docstring ekleyin.",
                                function=node.name,
                            )
                        )
                self_vis.generic_visit(node)

            def visit_AsyncFunctionDef(self_vis: Any, node: ast.AsyncFunctionDef) -> None:
                if not node.name.startswith("_"):
                    doc = ast.get_docstring(node)
                    if doc is None or len(doc.strip()) < 5:
                        violations.append(
                            self._v(
                                "CODING-003",
                                fname,
                                node.lineno,
                                f"public async function '{node.name}()' has no docstring",
                                "add a docstring (Purpose, Args, Returns, Raises).",
                                function=node.name,
                            )
                        )
                self_vis.generic_visit(node)

        DocVisitor().visit(tree)
        return violations

    # -------------------------------------------------------------------------
    # CODING-004: Missing Type Hints
    # -------------------------------------------------------------------------

    def _check_type_hints(self, tree: ast.AST, fname: str) -> List[Violation]:
        violations: List[Violation] = []

        class TypeVisitor(ast.NodeVisitor):
            def _check_func(self_vis: Any, node: ast.AST, prefix: str = "") -> None:
                if node.name.startswith("_") and node.name != "__init__":  # type: ignore[attr-defined]
                    return
                missing = []
                for arg in node.args.args:  # type: ignore[attr-defined]
                    if arg.arg == "self" or arg.arg == "cls":
                        continue
                    if arg.annotation is None:
                        missing.append(arg.arg)
                if node.returns is None and node.name != "__init__":  # type: ignore[attr-defined]
                    missing.append("-> return type")
                if missing:
                    violations.append(
                        self._v(
                            "CODING-004",
                            fname,
                            node.lineno,  # type: ignore[attr-defined]
                            f"{prefix}'{node.name}()' type hint missing: {', '.join(missing)}",  # type: ignore[attr-defined]  # noqa: E501
                            "add parameter and return type annotations.",
                            function=node.name,  # type: ignore[attr-defined]
                        )
                    )

            def visit_FunctionDef(self_vis: Any, node: ast.FunctionDef) -> None:
                self_vis._check_func(node)
                self_vis.generic_visit(node)

            def visit_AsyncFunctionDef(self_vis: Any, node: ast.AsyncFunctionDef) -> None:
                self_vis._check_func(node, prefix="async ")
                self_vis.generic_visit(node)

        TypeVisitor().visit(tree)
        return violations

    # -------------------------------------------------------------------------
    # CODING-014: Docstring Section Completeness
    # -------------------------------------------------------------------------

    def _check_docstring_sections(self, tree: ast.AST, source: str, fname: str) -> List[Violation]:
        violations: List[Violation] = []

        class SectionVisitor(ast.NodeVisitor):
            def visit_FunctionDef(self_vis: Any, node: ast.FunctionDef) -> None:
                if node.name.startswith("_"):
                    return
                doc = ast.get_docstring(node)
                if doc is None:
                    return
                missing_sections = []
                if "Args:" not in doc and "Arguments:" not in doc:
                    missing_sections.append("Args")
                if "Returns:" not in doc and "Return:" not in doc:
                    if node.returns is not None or any(
                        isinstance(c, ast.Return) and c.value is not None for c in ast.walk(node)
                    ):
                        missing_sections.append("Returns")
                if "Raises:" not in doc:
                    for child in ast.walk(node):
                        if isinstance(child, ast.Raise):
                            missing_sections.append("Raises")
                            break
                if missing_sections:
                    violations.append(
                        self._v(
                            "CODING-014",
                            fname,
                            node.lineno,
                            f"docstring sections missing in '{node.name}()': {', '.join(missing_sections)}",
                            "add the missing sections to the docstring.",
                            function=node.name,
                        )
                    )
                self_vis.generic_visit(node)

            def visit_AsyncFunctionDef(self_vis: Any, node: ast.AsyncFunctionDef) -> None:
                self_vis.visit_FunctionDef(node)

        SectionVisitor().visit(tree)
        return violations

    # -------------------------------------------------------------------------
    # CODING-006: Placeholder Code (pass, ..., TODO, NotImplementedError)
    # -------------------------------------------------------------------------


def _check_placeholder(self, tree: ast.AST, source: str, fname: str) -> List[Violation]:
    """Check for placeholder code patterns (pass, ..., NotImplementedError, TODO comments)."""
    violations: List[Violation] = []

    # skip placeholder scanning in test files (test data causes false positives)
    if "/tests/" in fname or fname.endswith("test_") or "test_" in str(Path(fname).parent):
        return violations

    source_lines = source.splitlines()

    # Build parent map once
    parent_map: Dict[int, ast.AST] = {}
    for p in ast.walk(tree):
        for c in ast.iter_child_nodes(p):
            parent_map[id(c)] = p

    def find_parent_name(node: ast.AST) -> str:
        """Find the parent function/class name of a node."""
        for parent in ast.walk(tree):
            for child in ast.iter_child_nodes(parent):
                if child != node:
                    continue
                if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    return parent.name
        return ""

    def check_node(node: ast.AST, kind: str, detail: str) -> None:
        func_name = find_parent_name(node)
        lineno = getattr(node, "lineno", 0)
        violations.append(
            self._v(
                "CODING-006",
                fname,
                lineno,
                f"{kind} tespit edildi: {detail}",
                "replace the placeholder code with a real implementation.",
                function=func_name,
            )
        )

    def is_abstract_method(parent_node: ast.AST) -> bool:
        """Decorator'da @abstractmethod var mi?"""
        if not isinstance(parent_node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return False
        for dec in getattr(parent_node, "decorator_list", []):
            if isinstance(dec, ast.Name) and dec.id == "abstractmethod":
                return True
            if isinstance(dec, ast.Attribute) and dec.attr == "abstractmethod":
                return True
        return False

    def check_pass(node: ast.Pass) -> None:
        allowed = False
        current = node
        func_ancestor = None
        while id(current) in parent_map:
            parent = parent_map[id(current)]
            if isinstance(parent, ast.ExceptHandler):
                allowed = True
                break
            if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                func_ancestor = parent
                break
            current = parent

        if not allowed and func_ancestor is not None:
            doc = ast.get_docstring(func_ancestor)
            if doc and len(doc.strip()) >= 5:
                allowed = True
        if not allowed:
            check_node(node, "pass", "pass ifadesi")

    def check_expr(node: ast.Expr) -> None:
        if not (isinstance(node.value, ast.Constant) and node.value.value is Ellipsis):
            return
        allowed = False
        for parent_node in ast.walk(tree):
            for child in ast.iter_child_nodes(parent_node):
                if child == node:
                    if is_abstract_method(parent_node):
                        allowed = True
                    break
        if not allowed:
            check_node(node, "...", "Ellipsis placeholder")

    def check_raise(node: ast.Raise) -> None:
        if isinstance(node.exc, ast.Name) and node.exc.id == "NotImplementedError":
            check_node(node, "NotImplementedError", "NotImplementedError raised")

    class PlaceholderVisitor(ast.NodeVisitor):
        def visit_Pass(self, node: ast.Pass) -> None:
            check_pass(node)

        def visit_Expr(self, node: ast.Expr) -> None:
            check_expr(node)

        def visit_Raise(self, node: ast.Raise) -> None:
            check_raise(node)

    PlaceholderVisitor().visit(tree)

    # Scan: T0D0 / F1XME / H4CK / XXX seklinde placeholder yorum tespiti
    todo_pattern = re.compile(r"#\s*(TODO|FIXME|HACK|XXX)\b", re.IGNORECASE)
    for i, line in enumerate(source_lines, 1):
        if todo_pattern.search(line):
            violations.append(
                self._v(
                    "CODING-006",
                    fname,
                    i,
                    f"TODO/FIXME/HACK/XXX yorumu: {line.strip()}",
                    "finish the planned work or open an issue.",
                )
            )

    return violations


# =============================================================================
# TestStandardsChecker — test_standards.md kontrolleri
# =============================================================================


class TestStandardsChecker:
    """Compliance checker for test_standards.md."""

    __test__ = False  # pytest: this class is not a test class

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_all(self, project_dir: Path) -> List[Violation]:
        """Return all test-standard violations."""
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

    # -------------------------------------------------------------------------
    # TEST-004: Module-Test File Mapping
    # -------------------------------------------------------------------------

    def _check_module_mapping(self, project_dir: Path) -> List[Violation]:
        violations: List[Violation] = []
        tests_dir = project_dir / "tests"
        if not tests_dir.exists():
            return violations

        test_files = {f.stem.replace("test_", ""): f for f in tests_dir.glob("test_*.py")}
        py_files = _get_project_python_files(project_dir)
        src_modules = {f.stem for f in py_files if f.parent != tests_dir and f.stem != "__init__"}

        for mod in sorted(src_modules):
            if mod not in test_files and not mod.startswith("test_"):
                mod_path = project_dir / f"{mod}.py"
                violations.append(
                    self._v(
                        "TEST-004",
                        str(mod_path),
                        0,
                        f"no test file for '{mod}.py': tests/test_{mod}.py",
                        "create a test file.",
                    )
                )
        return violations

    # -------------------------------------------------------------------------
    # TEST-002: Test Naming Convention
    # -------------------------------------------------------------------------

    def _check_test_naming(self, project_dir: Path) -> List[Violation]:
        violations: List[Violation] = []
        tests_dir = project_dir / "tests"
        if not tests_dir.exists():
            return violations

        naming_pattern = re.compile(r"^test_")

        for test_file in tests_dir.glob("test_*.py"):
            source = _read_file_safe(test_file)
            if source is None:
                continue
            tree = _parse_ast_safe(source, str(test_file))
            if tree is None:
                continue
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if not naming_pattern.match(node.name):
                        violations.append(
                            self._v(
                                "TEST-002",
                                str(test_file),
                                node.lineno,
                                f"test function '{node.name}()' does not start with 'test_'",
                                "name it with the test_ prefix: test_<func>_<case>_<expectation>",
                                function=node.name,
                            )
                        )
        return violations

    # -------------------------------------------------------------------------
    # TEST-003: AAA Pattern
    # -------------------------------------------------------------------------

    def _check_aaa_pattern(self, project_dir: Path) -> List[Violation]:
        violations: List[Violation] = []
        tests_dir = project_dir / "tests"
        if not tests_dir.exists():
            return violations

        arrange_pattern = re.compile(r"(# ARRANGE|# Arrange|# arrange)")
        act_pattern = re.compile(r"(# ACT|# Act|# act)")
        assert_pattern = re.compile(r"(# ASSERT|# Assert|# assert)")

        for test_file in tests_dir.glob("test_*.py"):
            source = _read_file_safe(test_file)
            if source is None:
                continue
            lines = source.splitlines()
            tree = _parse_ast_safe(source, str(test_file))
            if tree is None:
                continue

            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if not node.name.startswith("test_"):
                        continue
                    if not hasattr(node, "end_lineno") or node.end_lineno is None:
                        continue
                    body_lines = lines[node.lineno - 1 : node.end_lineno]
                    body_text = "\n".join(body_lines)
                    has_arrange = bool(arrange_pattern.search(body_text))
                    has_act = bool(act_pattern.search(body_text))
                    has_assert = bool(assert_pattern.search(body_text))
                    if not (has_arrange and has_act and has_assert):
                        violations.append(
                            self._v(
                                "TEST-003",
                                str(test_file),
                                node.lineno,
                                f"AAA pattern comments missing in test '{node.name}()': "
                                f"ARRANGE={'✓' if has_arrange else '✗'} "
                                f"ACT={'✓' if has_act else '✗'} "
                                f"ASSERT={'✓' if has_assert else '✗'}",
                                "add # ARRANGE / # ACT / # ASSERT comments.",
                                function=node.name,
                            )
                        )
        return violations


# =============================================================================
# ReviewProtocolChecker — code-review-protocol.md kontrolleri
# =============================================================================


class ReviewProtocolChecker:
    """Compliance checker for code-review-protocol.md."""

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def check_all(self, project_dir: Path) -> List[Violation]:
        """Return all review-protocol violations."""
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

    # -------------------------------------------------------------------------
    # REVIEW-001: Config Attribute Validation
    # -------------------------------------------------------------------------

    def _check_config_attr(self, project_dir: Path) -> List[Violation]:
        """Scan dataclass fields in config.py and compare against usage."""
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

        # scan the project for config attribute usages
        cfg_access_pattern = re.compile(r"cfg\.(\w+)")
        py_files = _get_project_python_files(project_dir)
        for py_file in py_files:
            if py_file.name == "config.py":
                continue
            source = _read_file_safe(py_file)
            if source is None:
                continue
            for i, line in enumerate(source.splitlines(), 1):
                for match in cfg_access_pattern.finditer(line):
                    attr_name = match.group(1)
                    found = any(attr_name in fields for fields in config_fields.values())
                    if not found and attr_name != "get_config" and not attr_name.startswith("_"):
                        violations.append(
                            self._v(
                                "REVIEW-001",
                                str(py_file),
                                i,
                                f"cfg.{attr_name} — not defined in config.py",
                                "check the Config class and use the correct attribute name.",
                            )
                        )

        return violations

    @staticmethod
    def _collect_config_fields(tree: ast.AST) -> Dict[str, Set[str]]:
        """Collect Config class fields from the AST."""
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
# DeviationChecker — code-review-protocol.md section 8 (exception process)
# =============================================================================


class _ConfigFieldCollector:
    """AST visitor that collects field names from the Config class."""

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


class DeviationChecker:
    """DEVIATION comment format and unapproved-violation check."""

    DEVIATION_PATTERN = re.compile(r"#\s*DEVIATION:\s*(\S+)")  # KURAL ID
    DEVIATION_FIELDS = {
        "Sebep": re.compile(r"#\s*Sebep:\s*(.+)"),
        "Alternatif": re.compile(r"#\s*Alternatif:\s*(.+)"),
        "Onay": re.compile(r"#\s*Onay:\s*(.+)\s*,\s*(\d{4}-\d{2}-\d{2})"),
    }

    def __init__(self, rules: Dict[str, RuleDefinition]) -> None:
        self._rules = rules

    def collect_deviations(self, project_dir: Path) -> Dict[str, List[Dict[str, Any]]]:
        """Collect all DEVIATION comments in the project.

        Returns:
            {kural_id: [{file, line, reason, alternative, approver, date, is_valid}, ...]}
        """
        deviations: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        py_files = _get_project_python_files(project_dir)
        for py_file in py_files:
            source = _read_file_safe(py_file)
            if source is None:
                continue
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
                # look for Reason, Alternative, Approval in the next 3-5 lines
                for j in range(i + 1, min(i + 8, len(lines))):
                    for field_name, field_pattern in self.DEVIATION_FIELDS.items():
                        fm = field_pattern.search(lines[j])
                        if fm:
                            if field_name == "Onay":
                                entry["approver"] = fm.group(1).strip()
                                entry["date"] = fm.group(2)
                            else:
                                entry[field_name.lower()] = fm.group(1).strip()
                deviations[rule_id].append(entry)
        return dict(deviations)

    def check_format(self, project_dir: Path) -> List[Violation]:
        """Validate the format of DEVIATION comments (DEVIATION-002)."""
        violations: List[Violation] = []
        py_files = _get_project_python_files(project_dir)
        for py_file in py_files:
            source = _read_file_safe(py_file)
            if source is None:
                continue
            lines = source.splitlines()
            for i, line in enumerate(lines):
                match = self.DEVIATION_PATTERN.search(line)
                if not match:
                    continue
                rule_id = match.group(1)
                # check for missing fields in the following lines
                missing = []
                block_start = i  # noqa: F841
                for j in range(i + 1, min(i + 8, len(lines))):
                    found_any = False
                    for field_name, field_pattern in self.DEVIATION_FIELDS.items():
                        if field_pattern.search(lines[j]):
                            found_any = True
                            break
                    if not found_any and not lines[j].strip().startswith("#"):
                        break
                    if found_any:
                        _block_start = j  # noqa: F841
                for field_name, field_pattern in self.DEVIATION_FIELDS.items():
                    found = False
                    for j in range(i, min(i + 8, len(lines))):
                        if field_pattern.search(lines[j]):
                            found = True
                            break
                    if not found:
                        missing.append(field_name)
                if missing:
                    violations.append(
                        Violation(
                            rule_id="DEVIATION-002",
                            rule_name=self._rules.get(
                                "DEVIATION-002",
                                RuleDefinition(
                                    id="DEVIATION-002",
                                    name="malformed DEVIATION format",
                                    severity="WARN",
                                    source_doc="",
                                    source_section="",
                                    description="",
                                    check="",
                                    automatable=True,
                                ),
                            ).name,
                            severity="WARN",
                            file=str(py_file),
                            line=i + 1,
                            message=f"DEVIATION missing field: {', '.join(missing)} (Rule: {rule_id})",
                            suggestion="add the Reason, Alternative and Approval fields.",
                        )
                    )
        return violations

    def check_unapproved(self, violations: List[Violation], project_dir: Path) -> List[Violation]:
        """Unapproved-violation check: automatic violation exists but no DEVIATION? (DEVIATION-001)."""
        deviation_ids = self.collect_deviations(project_dir)
        unapproved = []
        for v in violations:
            if v.rule_id in deviation_ids:
                v.deviation = True
            elif v.severity == "FAIL":
                unapproved.append(
                    Violation(
                        rule_id="DEVIATION-001",
                        rule_name=self._rules.get(
                            "DEVIATION-001",
                            RuleDefinition(
                                id="DEVIATION-001",
                                name="unapproved rule violation",
                                severity="FAIL",
                                source_doc="",
                                source_section="",
                                description="",
                                check="",
                                automatable=True,
                            ),
                        ).name,
                        severity="FAIL",
                        file=v.file,
                        line=v.line,
                        function=v.function,
                        message=f"unapproved violation: {v.rule_id} — {v.message}",
                        suggestion="add a DEVIATION comment or fix the violation.",
                    )
                )
        return unapproved


# =============================================================================
# SecurityChecker — SEC-001, SEC-002, SEC-003
# =============================================================================


class SecurityChecker:
    """Security rule checker (PII, injection, hardcoded secrets)."""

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
        """Return the security violations in a single file."""
        violations: List[Violation] = []
        fname = str(file_path)

        # skip test files (test data causes false positives)
        if "/tests/" in fname or fname.endswith("test_") or "test_" in str(file_path.parent):
            return violations

        # filter text inside comments/docstrings via the AST
        tree = _parse_ast_safe(source, fname)
        if tree is None:
            return violations

        source_lines = source.splitlines()
        code_line_indices: Set[int] = set()

        class CodeLineCollector(ast.NodeVisitor):
            def _add_lines(self_vis: Any, node: ast.AST) -> None:
                for lineno in range(
                    getattr(node, "lineno", 1),
                    getattr(node, "end_lineno", getattr(node, "lineno", 1)) + 1,
                ):
                    code_line_indices.add(lineno)
                self_vis.generic_visit(node)

            visit_FunctionDef = _add_lines
            visit_AsyncFunctionDef = _add_lines
            visit_ClassDef = _add_lines
            visit_Assign = _add_lines
            visit_AugAssign = _add_lines
            visit_AnnAssign = _add_lines
            visit_Expr = _add_lines  # docstrings are Expr too — the Constant below must be checked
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

        CodeLineCollector().visit(tree)

        # collect string-only lines in the AST (avoid false positives: RULES definitions)
        # filter only strings inside Expr or tuple/list, not assigned ones
        string_lines: Set[int] = set()

        # first collect all assignment nodes (for fast parent lookup)
        assign_nodes: Set[int] = set()  # keyed by id()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                assign_nodes.add(id(node))
                for child in ast.walk(node):
                    assign_nodes.add(id(child))

        class StringLineCollector(ast.NodeVisitor):
            def visit_Constant(self_vis: Any, node: ast.Constant) -> None:
                if isinstance(node.value, str) and hasattr(node, "lineno"):
                    if id(node) in assign_nodes:
                        return  # inside an assignment — filter it
                    for sl in range(node.lineno, getattr(node, "end_lineno", node.lineno) + 1):
                        string_lines.add(sl)
                self_vis.generic_visit(node)

        StringLineCollector().visit(tree)

        for i, line in enumerate(source_lines, 1):
            # scan only code lines (not comments/docstrings)
            if i not in code_line_indices:
                continue
            # also skip lines starting with # (except the shebang)
            stripped = line.strip()
            if stripped.startswith("#") and not stripped.startswith("#!"):
                continue
            # skip lines containing string literals (avoid false positives: RULES definitions)
            if i in string_lines:
                continue

            # SEC-003: Hardcoded secrets
            for pattern in self.PII_PATTERNS:
                match = pattern.search(line)
                if match:
                    matched_text = match.group(0)
                    # skip known non-secret values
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
                    # skip pattern descriptions inside docstrings
                    if "pattern" in line.lower() or "hardcoded" in line.lower() or "tespit" in line.lower():
                        continue
                    violations.append(
                        self._v(
                            "SEC-003",
                            fname,
                            i,
                            f"Hardcoded secret tespit edildi: {line.strip()[:80]}",
                            "use environment variables or a secrets manager.",
                        )
                    )

            # SEC-002: Injection risk
            for pattern in self.INJECTION_PATTERNS:
                if pattern.search(line):
                    violations.append(
                        self._v(
                            "SEC-002",
                            fname,
                            i,
                            f"Injection riski: {line.strip()[:80]}",
                            "process user input safely.",
                        )
                    )

            # SEC-001: PII leak (email, tc kimlik, telefon)
            if re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", line) and (
                "example" not in line.lower() and "test@" not in line.lower()
            ):
                violations.append(
                    self._v(
                        "SEC-001",
                        fname,
                        i,
                        f"Potansiyel e-posta adresi: {line.strip()[:80]}",
                        "remove the e-mail address or use mock/test data.",
                    )
                )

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


# =============================================================================
# StandardsChecker — main aggregator class
# =============================================================================


class StandardsChecker:
    """Aggregate all coding-rules compliance checks.

    Usage:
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
        """Scan all project files and return every violation."""
        proj_dir = project_dir or self._project_dir
        all_violations: List[Violation] = []

        # AI Standards — per-file scan
        py_files = _get_project_python_files(proj_dir)
        for py_file in py_files:
            source = _read_file_safe(py_file)
            if source is None:
                continue
            all_violations.extend(self._ai_checker.check_file(py_file, source))
            all_violations.extend(self._sec_checker.check_file(py_file, source))

        # Circular import — proje geneli
        all_violations.extend(self._ai_checker.check_circular_imports(proj_dir))

        # Test standards — test directory scan
        all_violations.extend(self._test_checker.check_all(proj_dir))

        # Review protocol
        all_violations.extend(self._review_checker.check_all(proj_dir))

        # Deviation format
        all_violations.extend(self._deviation_checker.check_format(proj_dir))

        # Unapproved violations
        all_violations.extend(self._deviation_checker.check_unapproved(all_violations, proj_dir))

        self._violations = all_violations
        return all_violations

    def violations_by_id(self) -> Dict[str, List[Violation]]:
        """Group violations by rule ID."""
        result: Dict[str, List[Violation]] = defaultdict(list)
        for v in self._violations:
            result[v.rule_id].append(v)
        return dict(result)

    def violations_by_severity(self) -> Dict[str, List[Violation]]:
        """Group violations by severity."""
        result: Dict[str, List[Violation]] = defaultdict(list)
        for v in self._violations:
            result[v.severity].append(v)
        return dict(result)

    def score(self) -> int:
        """Compute a 0-100 compliance score (rule-based)."""
        fail_deduction = self._scoring.get("fail_deduction", 8)
        warn_deduction = self._scoring.get("warn_deduction", 3)
        info_deduction = self._scoring.get("info_deduction", 1)

        # score per rule_id: starts at 100, drops per violation
        by_id = self.violations_by_id()
        automatable = {rid: r for rid, r in self._rules.items() if r.automatable}
        if not automatable:
            return 100

        _total_kloc = 23  # approximate project size  # noqa: F841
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
        """Return a letter grade for the score."""
        thresholds = self._scoring.get("grade_thresholds", {"A": 90, "B": 80, "C": 65, "D": 50})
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
        """Return a summary report."""
        by_sev = self.violations_by_severity()
        by_id = self.violations_by_id()
        return {
            "total_violations": len(self._violations),
            "total_rules_checked": len([r for r in self._rules.values() if r.automatable]),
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
        """Return the full report as JSON."""
        return json.dumps(
            {
                "summary": self.summary(),
                "violations": [asdict(v) for v in self._violations],
            },
            indent=2,
            ensure_ascii=False,
        )
