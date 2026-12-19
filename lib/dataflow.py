"""
Data Flow & Taint Analysis — Faz 4.
AST tabanli veri akisi grafigi ve taint (kirlilik) analizi.

Regex otesine gecerek gercek statik analiz yapar:
  - Variable tracking: tanimlandi → degisti → kullanildi
  - Use-before-def tespiti
  - Taint flow: kaynak (input, request) → sink (SQL, eval, subprocess)
  - Sanitization kontrolu: arada temizleme var mi?

Kullanim:
    df = DataFlowAnalyzer()
    df.analyze(code)
    issues = df.find_taint_flows()
"""

import ast
import logging
from collections import defaultdict
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Set

logger = logging.getLogger(__name__)


@dataclass
class VarDef:
    """Bir degisken tanimi."""

    name: str
    line: int
    source: str = ""  # nereden geldi? (literal, function_call, input, etc.)
    sanitized: bool = False


@dataclass
class VarUse:
    """Bir degisken kullanimi."""

    name: str
    line: int
    context: str = ""  # hangi baglamda? (assignment, condition, call_arg, etc.)


@dataclass
class TaintFlow:
    """Kaynak → Sink taint akisi."""

    source_var: str
    source_line: int
    source_type: str  # "user_input", "file_read", "env_var", "network"
    sink_var: str
    sink_line: int
    sink_type: str  # "sql", "eval", "subprocess", "file_write", "os_command"
    sanitized: bool = False
    sanitizer_line: int = 0
    severity: str = "high"


class DataFlowAnalyzer:
    """AST tabanli veri akisi ve taint analizi."""

    # Taint sources: kullanici/ortamdan gelen veri
    TAINT_SOURCES = {
        "input": "user_input",
        "request.args.get": "user_input",
        "request.form.get": "user_input",
        "request.json.get": "user_input",
        "sys.argv": "user_input",
        "os.environ.get": "env_var",
        "os.getenv": "env_var",
        "open(": "file_read",  # bug_scanner: false positive, dict key not function call
        "Path(": "file_read",
        "socket.recv": "network",
        "requests.get": "network",
        "urlopen": "network",
    }

    # Taint sinks: tehlikeli kullanim noktalari
    TAINT_SINKS = {
        ".execute(": "sql",
        ".executemany(": "sql",
        ".executescript(": "sql",
        "eval(": "eval",
        "exec(": "eval",
        "subprocess.run(": "subprocess",
        "subprocess.call(": "subprocess",
        "subprocess.Popen(": "subprocess",
        "os.system(": "os_command",
        "os.popen(": "os_command",
        ".write(": "file_write",
        "yaml.load(": "deserialization",
        "pickle.load(": "deserialization",
        "json.loads(": "deserialization",
        "render_template_string(": "template_injection",
    }

    # Sanitizer fonksiyonlar
    SANITIZERS = {
        "escape",
        "quote",
        "html.escape",
        "markupsafe.escape",
        "re.escape",
        "urllib.parse.quote",
        "str.replace",
        "strip",
        "lstrip",
        "rstrip",
        "clean",
        "sanitize",
        "validate",
        "int(",
        "float(",
        "bool(",
    }

    def __init__(self) -> None:
        self._defs: Dict[str, List[VarDef]] = defaultdict(list)
        self._uses: Dict[str, List[VarUse]] = defaultdict(list)
        self._taint_vars: Set[str] = set()
        self._sanitized_vars: Set[str] = set()
        self._flows: List[TaintFlow] = []

    def analyze(self, code: str) -> None:
        """Kod parcacigini analiz et."""
        try:
            tree = ast.parse(code)
        except SyntaxError:
            return

        self._reset()
        self._walk(tree, set())
        self._find_flows()

    def _reset(self) -> None:
        self._defs.clear()
        self._uses.clear()
        self._taint_vars.clear()
        self._sanitized_vars.clear()
        self._flows.clear()

    def _walk(
        self, node: ast.AST, scope: Set[str], parent: Optional[ast.AST] = None
    ) -> None:
        """Rekursif AST yuruyusuyle degisken tanim ve kullanimlarini topla."""

        # Assignment: x = ...
        if isinstance(node, ast.Assign):
            for target in node.targets:
                self._handle_assign_target(target, node.value, node.lineno)

        # AugAssign: x += ...
        elif isinstance(node, ast.AugAssign):
            self._handle_assign_target(node.target, node.value, node.lineno)

        # AnnAssign: x: int = ...
        elif isinstance(node, ast.AnnAssign) and node.target:
            self._handle_assign_target(node.target, node.value, node.lineno)

        # Name: bare variable reference
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            name = node.id
            if not name.startswith("__"):
                self._uses[name].append(VarUse(name=name, line=node.lineno))

        # Call: function call — check for taint sources/sinks
        elif isinstance(node, ast.Call):
            self._check_taint_call(node)

        # Recurse
        for child in ast.iter_child_nodes(node):
            self._walk(child, scope, node)

    def _handle_assign_target(
        self, target: ast.AST, value: Optional[ast.AST], lineno: int
    ) -> None:
        """Atama hedefini isle."""
        if not isinstance(target, ast.Name):
            return
        name = target.id
        is_tainted, is_sanitized = self._check_value_taint(value)
        source = self._infer_source(value)
        vdef = VarDef(
            name=name, line=lineno, source=source, sanitized=bool(is_sanitized)
        )
        self._defs[name].append(vdef)
        if is_tainted:
            self._taint_vars.add(name)
        if is_sanitized:
            self._sanitized_vars.add(name)

    def _check_value_taint(self, value: Optional[ast.AST]) -> tuple[bool, bool]:
        """Value'dan taint ve sanitize durumunu kontrol et."""
        if not isinstance(value, ast.Call):
            return (False, False)
        call_str = self._call_to_str(value)
        is_tainted = any(src in call_str for src in self.TAINT_SOURCES)
        is_sanitized = any(san in call_str for san in self.SANITIZERS)
        return (is_tainted, is_sanitized)

    def _infer_source(self, value: Optional[ast.AST]) -> str:
        """Atama degerinden kaynak tipini cikar."""
        if isinstance(value, ast.Constant):
            return f"literal:{type(value.value).__name__}"
        if value is None:
            return "none"
        return ""

    def _check_taint_call(self, node: ast.Call) -> None:
        """Fonksiyon cagrisinda taint sink var mi kontrol et."""
        call_str = self._call_to_str(node)
        for sink_pattern, sink_type in self.TAINT_SINKS.items():
            if sink_pattern not in call_str:
                continue
            self._check_tainted_args(node, sink_type)

    def _check_tainted_args(self, node: ast.Call, sink_type: str) -> None:
        for arg in node.args:
            for var_name in self._extract_vars(arg):
                if var_name not in self._taint_vars:
                    continue
                sanitized = var_name in self._sanitized_vars
                self._add_taint_flow(var_name, node.lineno, sink_type, sanitized)

    def _add_taint_flow(
        self, var_name: str, sink_line: int, sink_type: str, sanitized: bool
    ) -> None:
        source_line = self._defs[var_name][-1].line if self._defs[var_name] else 0
        self._flows.append(
            TaintFlow(
                source_var=var_name,
                source_line=source_line,
                source_type=self._get_source_type(var_name),
                sink_var=var_name,
                sink_line=sink_line,
                sink_type=sink_type,
                sanitized=sanitized,
                sanitizer_line=0 if sanitized else 0,
                severity="low" if sanitized else "high",
            )
        )

    def _find_flows(self) -> None:
        """Kullanima dayali ek taint flow'lari bul."""
        for var_name in self._taint_vars:
            if var_name in self._sanitized_vars:
                continue
            # Bu degisken bir sink'te kullaniliyor mu?
            # Uses zaten call analizinde ele alindi — burada ek kontrol gerekmez.

    def _call_to_str(self, node: ast.Call) -> str:
        """AST Call node'unu string temsiline cevir."""
        try:
            return ast.unparse(node)
        except Exception as e:
            logger.debug(f"AST unparse failed: {e}", exc_info=True)
            return ""

    def _extract_vars(self, node: ast.AST) -> Set[str]:
        """AST dugumunden degisken isimlerini cikar."""
        vars_found: Set[str] = set()
        for child in ast.walk(node):
            if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Load):
                vars_found.add(child.id)
        return vars_found

    def _get_source_type(self, var_name: str) -> str:
        if var_name in self._defs and self._defs[var_name]:
            return self._defs[var_name][-1].source
        return "unknown"

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def find_taint_flows(self) -> List[Dict[str, Any]]:
        """Taint akislarini dict olarak dondur."""
        return [
            {
                "source_var": f.source_var,
                "source_line": f.source_line,
                "source_type": f.source_type,
                "sink_type": f.sink_type,
                "sink_line": f.sink_line,
                "sanitized": f.sanitized,
                "severity": f.severity,
                "message": self._flow_message(f),
            }
            for f in self._flows
        ]

    def find_unused_vars(self) -> List[Dict[str, Any]]:
        """Tanımlanıp kullanılmayan degiskenleri bul."""
        unused = []
        for name, defs in self._defs.items():
            if name.startswith("_"):
                continue
            uses = self._uses.get(name, [])
            if not uses:
                unused.append(
                    {
                        "variable": name,
                        "defined_at": defs[-1].line,
                        "defined_count": len(defs),
                    }
                )
        return unused

    def find_use_before_def(self) -> List[Dict[str, Any]]:
        """Tanımlanmadan once kullanilan degiskenleri bul."""
        issues = []
        for name, uses in self._uses.items():
            if name.startswith("_"):
                continue
            defs = self._defs.get(name, [])
            if not defs:
                continue  # external/global — ignore
            first_def_line = min(d.line for d in defs)
            for use in uses:
                if use.line < first_def_line:
                    issues.append(
                        {
                            "variable": name,
                            "used_at_line": use.line,
                            "first_defined_at": first_def_line,
                        }
                    )
        return issues

    @staticmethod
    def _flow_message(flow: TaintFlow) -> str:
        if flow.sanitized:
            return (
                f"Tainted data '{flow.source_var}' (from {flow.source_type}) "
                f"reaches {flow.sink_type} at line {flow.sink_line}, "
                f"but was sanitized — low risk"
            )
        return (
            f"CRITICAL: Tainted data '{flow.source_var}' (from {flow.source_type}) "
            f"reaches {flow.sink_type} at line {flow.sink_line} WITHOUT sanitization"
        )


def analyze_code_security(code: str) -> Dict[str, Any]:
    """Hizli guvenlik analizi — taint flow'larini dondurur."""
    analyzer = DataFlowAnalyzer()
    analyzer.analyze(code)
    return {
        "taint_flows": analyzer.find_taint_flows(),
        "unused_vars": analyzer.find_unused_vars(),
        "use_before_def": analyzer.find_use_before_def(),
        "total_issues": len(analyzer.find_taint_flows()),
    }
