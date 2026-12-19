"""
Bug Pattern Scanner — Yaygin hata desenlerini tespit eder.

Tespit edilen pattern'ler:
  - Resource leak: open() without close() / with statement
  - Bare except: except: (KeyboardInterrupt dahil her seyi yutar)
  - Mutable default: def foo(x=[])  → shared mutable state
  - None comparison: if x == None → if x is None
  - Dangerous except: except: pass (sessiz hata yutma)
  - Unused import detection (via metadata)
  - Overly broad except: except Exception: pass
  - Shadowing: builtin isimlerini golgeleme (list, dict, id, type)
  - Eval/exec usage: guvenlik riski
  - Hardcoded secrets: password = "..." pattern

Her tespit icin:
  - severity: error / warning / info
  - cwe_id: ilgili CWE guvenlik referansi
  - fix: onerilen duzeltme

Kullanim:
    scanner = BugScanner()
    scanner.load("./data/code_metadata.json")
    bugs = scanner.scan()
"""

import ast
import json
import logging
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class BugScanner:
    """Otomatik bug pattern tarayici.

    12 kural tabanli guvenlik ve kalite kontrolu.
    Her tespit CWE (Common Weakness Enumeration) ID'si ile referanslanir.
    """

    RULES = [
        # (rule_id, severity, pattern_description, cwe_id)
        # -- Existing 12 --
        (
            "resource_leak",
            "warning",
            "Resource leak: open() without context manager",
            "CWE-404",
        ),
        (
            "bare_except",
            "error",
            "Bare except: catches all exceptions including SystemExit",
            "CWE-396",
        ),
        (
            "mutable_default",
            "warning",
            "Mutable default argument (shared state)",
            "CWE-000",
        ),
        ("none_compare", "info", "Use 'is None' instead of '== None'", "CWE-000"),
        ("silent_pass", "error", "except: pass — silent error suppression", "CWE-390"),
        (
            "broad_except_pass",
            "warning",
            "except Exception: pass without logging",
            "CWE-390",
        ),
        ("shadow_builtin", "warning", "Variable shadows builtin name", "CWE-000"),
        ("eval_usage", "error", "eval()/exec() usage — code injection risk", "CWE-95"),
        ("hardcoded_secret", "error", "Hardcoded credentials/secrets", "CWE-798"),
        (
            "regex_dos",
            "info",
            "Potentially unsafe regex (backtracking risk)",
            "CWE-1333",
        ),
        (
            "assert_production",
            "info",
            "assert in non-test code (stripped with -O)",
            "CWE-617",
        ),
        ("yoda_condition", "info", "Yoda condition (if None == x)", "CWE-000"),
        # -- Faz 2: Yeni 18 kural --
        (
            "sql_injection",
            "error",
            "Potential SQL injection via string formatting",
            "CWE-89",
        ),
        (
            "command_injection",
            "error",
            "Potential command injection via subprocess",
            "CWE-77",
        ),
        (
            "path_traversal",
            "error",
            "Path traversal risk via user input in file paths",
            "CWE-22",
        ),
        ("thread_leak", "warning", "Thread created without join/daemon", "CWE-404"),
        (
            "connection_leak",
            "warning",
            "Network connection without explicit close",
            "CWE-404",
        ),
        ("unclosed_iterator", "warning", "Generator/iterator not closed", "CWE-772"),
        # CWE-000 removed: ("type_confusion", ...),
        # CWE-000 removed: ("none_check_missing", ...),
        (
            "nested_loop_On2",
            "warning",
            "O(n^2) nested loop — potential perf issue",
            "CWE-1173",
        ),
        ("unnecessary_copy", "info", "Unnecessary list/dict copy in loop", "CWE-1173"),
        (
            "race_condition",
            "error",
            "Potential race condition on shared state",
            "CWE-362",
        ),
        (
            "deadlock_risk",
            "error",
            "Potential deadlock — nested lock acquisition",
            "CWE-833",
        ),
        (
            "unprotected_shared",
            "warning",
            "Shared state access without synchronization",
            "CWE-362",
        ),
        # CWE-000 removed: ("god_function_lines", ...),
        # NOTE: deep_nesting_critical (CWE-000) kaldirildi — keyfi esik, gercek CWE degil
        ("broad_except_critical", "warning", "Too broad exception handling", "CWE-396"),
        (
            "missing_return",
            "warning",
            "Function with multiple return paths may miss one",
            "CWE-000",
        ),
        ("unchecked_input", "warning", "User input used without validation", "CWE-20"),
        # -- Faz 3: Performans / verimlilik kurallari (22 Eki) --
        (
            "repeated_subprocess",
            "warning",
            "Subprocess call per invocation — repeated interpreter+import startup in long-lived process (no worker/pool reuse)",
            "CWE-400",
        ),
        (
            "blocking_in_async",
            "warning",
            "Synchronous blocking call (subprocess/sleep/sync-I-O) — blocks event loop / call path in async or long-lived context",
            "CWE-401",
        ),
    ]

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._loaded = False

    # ------------------------------------------------------------------
    # Load
    # ------------------------------------------------------------------

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        """Kod metadata JSON dosyasını yükle."""
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False
        self._loaded = True
        return True

    # ------------------------------------------------------------------
    # Scan
    # ------------------------------------------------------------------

    def scan(self) -> List[Dict[str, Any]]:
        """Tum kodu tara, bug pattern'lerini bul."""
        if not self._loaded:
            return []
        all_bugs = []
        for ch in self._chunks:
            bugs = self._scan_chunk(ch)
            all_bugs.extend(bugs)
        # Severity'ye gore sirala
        all_bugs.sort(
            key=lambda b: {"error": 0, "warning": 1, "info": 2}.get(b["severity"], 3)
        )
        return all_bugs

    def scan_function(self, func_name: str) -> List[Dict[str, Any]]:
        """Tek fonksiyonu tara."""
        for ch in self._chunks:
            if ch.get("function_name") == func_name:
                return self._scan_chunk(ch)
        return []

    def scan_file(self, file_path: str) -> List[Dict[str, Any]]:
        """Tek dosyadaki kodu tara (metadata chunk'lari dosya bazinda filtrelenir).

        Dosya metadata'da yoksa (index eski veya kapsam disi) bos liste doner;
        CLI katmani bunu "metadata'da bulunamadi" olarak raporlar.
        """
        if not self._loaded:
            return []
        target = str(Path(file_path).resolve())
        all_bugs: List[Dict[str, Any]] = []
        for ch in self._chunks:
            ch_file = ch.get("file", "")
            if not ch_file:
                continue
            try:
                if str(Path(ch_file).resolve()) != target:
                    continue
            except OSError:
                continue
            all_bugs.extend(self._scan_chunk(ch))
        all_bugs.sort(
            key=lambda b: {"error": 0, "warning": 1, "info": 2}.get(b["severity"], 3)
        )
        return all_bugs

    def file_in_metadata(self, file_path: str) -> bool:
        """Verilen dosya metadata'da (indexte) var mi?"""
        target = str(Path(file_path).resolve())
        for ch in self._chunks:
            ch_file = ch.get("file", "")
            if ch_file:
                try:
                    if str(Path(ch_file).resolve()) == target:
                        return True
                except OSError:
                    continue
        return False

    def summary(self) -> Dict[str, Any]:
        """Bug taramasi ozeti."""
        bugs = self.scan()
        by_severity: defaultdict[str, int] = defaultdict(int)
        by_rule: defaultdict[str, int] = defaultdict(int)
        for b in bugs:
            by_severity[b["severity"]] += 1
            by_rule[b["rule"]] += 1

        # Risk skoru: error×10 + warning×3 + info×1
        risk = by_severity.get("error", 0) * 10 + by_severity.get("warning", 0) * 3

        return {
            "total_bugs": len(bugs),
            "by_severity": dict(by_severity),
            "by_rule": dict(by_rule),
            "risk_score": risk,
            "assessment": (
                "critical"
                if risk > 100
                else "high" if risk > 40 else "medium" if risk > 10 else "low"
            ),
            "top_bugs": bugs,
        }

    # ------------------------------------------------------------------
    # Per-chunk scanning
    # ------------------------------------------------------------------

    def _scan_chunk(self, ch: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Tek bir kod parçasını tüm bug pattern'lerine karşı tara."""
        text = ch.get("text", "")
        fn = ch.get("function_name", "") or "(top-level)"
        loc = f"{ch.get('file', '?')}:{ch.get('start_line', 0)}"
        bugs: list[Dict[str, Any]] = []

        # Skip non-code files (docs, data, config files without code)
        fpath = ch.get("file", "")
        if any(
            fpath.endswith(ext)
            for ext in (".md", ".json", ".txt", ".sh", ".yml", ".yaml", ".toml")
        ):
            return bugs
        if "test_" in Path(fpath).name or "/tests/" in fpath:
            return bugs

        # Docstring/string temizligi
        clean = _strip_code(text)

        # Module-level checker functions
        bugs.extend(_check_resource_leak(text, fn, loc))
        bugs.extend(_check_bare_except(text, fn, loc))
        bugs.extend(_check_mutable_default(text, fn, loc))
        bugs.extend(_check_none_compare(text, fn, loc))
        bugs.extend(_check_silent_pass(text, fn, loc))
        bugs.extend(_check_broad_except_pass(text, fn, loc))
        bugs.extend(_check_shadow_builtin(text, fn, loc))
        bugs.extend(_check_eval_exec(text, fn, loc))
        bugs.extend(_check_hardcoded_secret(text, fn, loc))
        if "test_" not in ch.get("file", ""):
            bugs.extend(_check_assert(text, fn, loc))
        bugs.extend(_check_sql_injection(clean, fn, loc))
        bugs.extend(_check_command_injection(clean, fn, loc))
        bugs.extend(_check_path_traversal(clean, fn, loc))
        bugs.extend(_check_race_condition(clean, fn, loc))
        bugs.extend(_check_deadlock_risk(clean, fn, loc))
        bugs.extend(_check_nested_loop(clean, fn, loc))
        bugs.extend(_check_regex_dos(text, fn, loc))
        bugs.extend(_check_yoda_condition(text, fn, loc))
        bugs.extend(_check_thread_leak(text, fn, loc))
        bugs.extend(_check_connection_leak(text, fn, loc))
        bugs.extend(_check_unclosed_iterator(text, fn, loc))
        # CWE-000 removed
        # CWE-000 removed
        bugs.extend(_check_unnecessary_copy(text, fn, loc))
        bugs.extend(_check_unprotected_shared(text, fn, loc))
        # CWE-000 removed
        # deep_nesting_critical kurali kaldirildi — keyfi esik
        bugs.extend(_check_broad_except_critical(text, fn, loc))
        bugs.extend(_check_missing_return(text, fn, loc))
        bugs.extend(_check_unchecked_input(text, fn, loc))
        # Faz 3: Performans / verimlilik (22 Eki) — MCP yavaslatma hatasi sinifi.
        # clean (string/docstring-stripped) kullanilir: kod tarafindaki gercek
        # subprocess/time.sleep cagrilarini yakalar, docstring/str icindeki
        # anilari (false positive) yikar.
        bugs.extend(_check_repeated_subprocess(clean, fn, loc))
        bugs.extend(_check_blocking_in_async(clean, fn, loc))

        return bugs

    # ------------------------------------------------------------------
    # Rule implementations (module-level functions below)
    # ------------------------------------------------------------------
    # Rule implementations
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # Shared helpers for regex-fallback checks
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # Faz 2: Yeni Guvenlik ve Performans Kurallari
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------


# =============================================================================
# Module-Level Bug Checkers (Faz 1.1: God Class refaktor)
# =============================================================================


def _check_resource_leak(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    if re.search(r"\bopen\(", text):
        lines = text.split("\n")
        has_with = any(
            re.search(r"\b(with|async\s+with)\b", item) and "open(" in item
            for item in lines
        )
        has_close = any(".close()" in item for item in lines)
        if not has_with and not has_close:
            bugs.append(
                _bug(
                    "resource_leak",
                    "warning",
                    loc,
                    fn,
                    "open() without 'with' statement or .close() — resource leak possible",
                    "CWE-404",
                    "Use 'with open(path) as f:' to ensure file is closed",
                )
            )
        elif not has_with and has_close:
            bugs.append(
                _bug(
                    "resource_leak",
                    "info",
                    loc,
                    fn,
                    "Manual .close() — consider 'with' for exception safety",
                    "CWE-404",
                    "Replace with 'with open(...) as f:' pattern",
                )
            )
    if re.search(r"\b(psycopg2\.connect|sqlite3\.connect)\(", text):
        if "with " not in text and ".close()" not in text:
            bugs.append(
                _bug(
                    "resource_leak",
                    "warning",
                    loc,
                    fn,
                    "DB connection without explicit close — connection leak",
                    "CWE-404",
                    "Use context manager or ensure .close() in finally",
                )
            )
    return bugs


def _get_ast(text: str) -> Optional[ast.AST]:
    import ast

    try:
        return ast.parse(text)
    except SyntaxError:
        import textwrap

        try:
            return ast.parse(textwrap.dedent(text))
        except Exception as e:
            logger.debug(f"AST parse fallback failed: {e}", exc_info=True)
            return None


def _check_bare_except(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:

    tree = _get_ast(text)
    if tree:
        return _bare_except_ast(tree, loc, fn)
    return _bare_except_regex(text, fn, loc)


def _bare_except_ast(tree: ast.AST, loc: str, fn: str) -> List[Dict[str, Any]]:
    bugs: list[Dict[str, Any]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Try):
            continue
        _collect_bare_handlers(node, bugs, loc, fn)
    return bugs


def _collect_bare_handlers(
    node: ast.AST, bugs: list[Dict[str, Any]], loc: str, fn: str
) -> None:
    for handler in node.handlers:  # type: ignore[attr-defined]
        if handler.type is not None:
            continue
        bugs.append(
            _bug(
                "bare_except",
                "error",
                loc,
                fn,
                f"Line {handler.lineno}: Bare 'except:' catches SystemExit and KeyboardInterrupt",
                "CWE-396",
                "Use 'except Exception as e:' with logging",
            )
        )


def _bare_except_regex(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    lines = text.split("\n")
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if "#" in stripped:
            stripped = stripped.split("#", 1)[0].strip()
        line_no_strings = re.sub(r"(\"[^\"]*\"|\'[^\']*\')", '""', stripped)
        if re.search(r"\bexcept\s*:", line_no_strings):
            bugs.append(
                _bug(
                    "bare_except",
                    "error",
                    loc,
                    fn,
                    f"Line {idx}: Bare 'except:' catches SystemExit and KeyboardInterrupt",
                    "CWE-396",
                    "Use 'except Exception as e:' with logging",
                )
            )
    return bugs


def _check_mutable_default(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    for m in re.finditer(
        r"def \w+\([^)]*=\s*(\[\s*\]|\{\s*\}|dict\(\)|list\(\)|set\(\))", text
    ):
        bugs.append(
            _bug(
                "mutable_default",
                "warning",
                loc,
                fn,
                "Mutable default argument — shared across all calls",
                "CWE-000",
                "Use None as default: def foo(x=None): if x is None: x = []",
            )
        )
    return bugs


def _check_none_compare(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    for m in re.finditer(r"(?<!\bis\s)(?<!\bis not\s)(\w+)\s*==\s*None", text):
        var = m.group(1)
        bugs.append(
            _bug(
                "none_compare",
                "info",
                loc,
                fn,
                f"'{var} == None' should be '{var} is None'",
                "CWE-000",
                f"Use 'if {var} is None:' for singleton comparison",
            )
        )
    return bugs


def _clean_line(line: str) -> str:
    """Yorum ve string literal'lari temizle."""
    s = line.split("#", 1)[0].strip()
    return re.sub(r"(\"[^\"]*\"|\'[^\']*\')", '""', s)


def _strip_code(code: str) -> str:
    """Docstring ve cok satirli string'leri temizle, sadece kodu birak."""
    # Cok satirli string/docstring temizle
    clean = re.sub(r'"{3}.*?"{3}', '""', code, flags=re.DOTALL)
    clean = re.sub(r"'{3}.*?'{3}", '""', clean, flags=re.DOTALL)
    # Tek satir string temizle (2 pass nested icin)
    for _ in range(2):
        clean = re.sub(r'(["\'])(?:(?!\1).)*?\1', '""', clean)
    return clean


def _next_code_line(lines: list[str], start: int) -> int:
    """start'tan sonraki bos/yorum olmayan satirin index'ini bul."""
    for i in range(start, len(lines)):
        stripped = lines[i].strip()
        if stripped and not stripped.startswith("#"):
            return i
    return len(lines)


def _check_silent_pass(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Bare except: pass tespiti — AST + regex fallback."""
    tree = _get_ast(text)
    if tree:
        return _silent_pass_ast(tree, loc, fn)
    return _silent_pass_regex(text, fn, loc)


def _silent_pass_ast(tree: ast.AST, loc: str, fn: str) -> List[Dict[str, Any]]:
    bugs: list[Dict[str, Any]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Try):
            continue
        _collect_silent_handlers(node, bugs, loc, fn)
    return bugs


def _collect_silent_handlers(
    node: ast.AST, bugs: list[Dict[str, Any]], loc: str, fn: str
) -> None:
    for h in node.handlers:  # type: ignore[attr-defined]
        if h.type is not None or not _is_pass_body(h.body):
            continue
        bugs.append(
            _bug(
                "silent_pass",
                "error",
                loc,
                fn,
                f"Line {h.lineno}: except: pass — error completely suppressed",
                "CWE-390",
                "At minimum log the error",
            )
        )


def _silent_pass_regex(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        if not re.search(r"\bexcept\s*:", _clean_line(line)):
            continue
        ni = _next_code_line(lines, idx + 1)
        if ni < len(lines) and _clean_line(lines[ni]) in ("pass", "..."):
            bugs.append(
                _bug(
                    "silent_pass",
                    "error",
                    loc,
                    fn,
                    f"Line {idx+1}: except: pass — error completely suppressed",
                    "CWE-390",
                    "At minimum log the error",
                )
            )
    return bugs


def _is_pass_body(body: list[str]) -> bool:
    """AST body sadece pass/... mi?"""
    return (
        len(body) == 1
        and isinstance(body[0], (ast.Pass, ast.Constant))
        and (not hasattr(body[0], "value") or body[0].value is Ellipsis)
    )


def _check_broad_except_pass(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """except Exception: pass tespiti — AST + regex fallback."""
    # Smart filter: logger.debug/logging call varsa normal except, ihlal degil
    if any(log_kw in text for log_kw in ("logger.", "logging.", "LOG.")):
        return []
    tree = _get_ast(text)
    if tree:
        return _broad_except_pass_ast(tree, loc, fn)
    return _broad_except_pass_regex(text, fn, loc)


def _broad_except_pass_ast(tree: ast.AST, loc: str, fn: str) -> List[Dict[str, Any]]:
    bugs: list[Dict[str, Any]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Try):
            continue
        _collect_broad_handlers(node, bugs, loc, fn)
    return bugs


def _collect_broad_handlers(
    node: ast.AST, bugs: list[Dict[str, Any]], loc: str, fn: str
) -> None:
    for h in node.handlers:  # type: ignore[attr-defined]
        if h.type is None:
            continue
        if ast.unparse(h.type) not in ("Exception", "BaseException"):
            continue
        if not _is_pass_body(h.body):
            continue
        bugs.append(
            _bug(
                "broad_except_pass",
                "warning",
                loc,
                fn,
                f"Line {h.lineno}: 'except Exception: pass' silences all errors",
                "CWE-390",
                "Log the exception or re-raise after logging",
            )
        )


def _broad_except_pass_regex(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        if not re.search(r"\bexcept\s+Exception\b", _clean_line(line)):
            continue
        ni = _next_code_line(lines, idx + 1)
        if ni < len(lines) and _clean_line(lines[ni]) in ("pass", "..."):
            bugs.append(
                _bug(
                    "broad_except_pass",
                    "warning",
                    loc,
                    fn,
                    f"Line {idx+1}: 'except Exception: pass' silences all errors",
                    "CWE-390",
                    "Log the exception or re-raise after logging",
                )
            )
    return bugs


def _check_shadow_builtin(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Builtin isim golgeleme tespiti — AST + regex fallback."""
    builtins = {
        "list",
        "dict",
        "set",
        "id",
        "type",
        "str",
        "int",
        "float",
        "bool",
        "input",
        "filter",
        "map",
        "sum",
        "min",
        "max",
        "len",
        "open",
        "file",
        "object",
        "super",
        "property",
        "staticmethod",
    }
    tree = _get_ast(text)
    if tree:
        return _shadow_builtin_ast(tree, builtins, loc, fn)
    return _shadow_builtin_regex(text, builtins, fn, loc)


def _shadow_builtin_ast(
    tree: ast.AST, builtins: set[str], loc: str, fn: str
) -> List[Dict[str, Any]]:
    bugs: list[Dict[str, Any]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            _check_shadow_target(target, builtins, bugs, loc, fn)
    return bugs


def _shadow_builtin_regex(
    text: str, builtins: set[str], fn: str, loc: str
) -> List[Dict[str, Any]]:
    bugs = []
    lines = text.split("\n")
    for idx, line in enumerate(lines, 1):
        cl = _clean_line(line)
        m = re.search(r"^\s*(\w+)\s*=\s*[^=]", cl)
        if m and m.group(1) in builtins:
            bugs.append(
                _bug(
                    "shadow_builtin",
                    "warning",
                    loc,
                    fn,
                    f"Variable '{m.group(1)}' shadows builtin",
                    "CWE-000",
                    f"Rename variable to avoid shadowing builtin '{m.group(1)}'",
                )
            )
    return bugs


def _check_shadow_target(
    target: ast.AST, builtins: set[str], bugs: list[Dict[str, Any]], loc: str, fn: str
) -> None:
    """AST target node'da builtin golgeleme kontrolu."""
    if isinstance(target, ast.Name) and target.id in builtins:
        bugs.append(
            _bug(
                "shadow_builtin",
                "warning",
                loc,
                fn,
                f"Variable '{target.id}' shadows builtin",
                "CWE-000",
                f"Rename variable to avoid shadowing builtin '{target.id}'",
            )
        )
    elif isinstance(target, (ast.Tuple, ast.List)):
        for elt in target.elts:
            _check_shadow_target(elt, builtins, bugs, loc, fn)


def _check_eval_exec(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:

    tree = _get_ast(text)
    if tree:
        return _eval_exec_ast(tree, loc, fn)
    return _eval_exec_regex(text, fn, loc)


def _eval_exec_ast(tree: ast.AST, loc: str, fn: str) -> List[Dict[str, Any]]:
    bugs = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        if not isinstance(node.func, ast.Name):
            continue
        if node.func.id not in ("eval", "exec", "compile"):
            continue
        bugs.append(
            _bug(
                "eval_usage",
                "error",
                loc,
                fn,
                f"{node.func.id}() usage — potential code injection vulnerability",
                "CWE-95",
                f"Remove {node.func.id}() or strictly validate input",
            )
        )
    return bugs


def _eval_exec_regex(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    lines = text.split("\n")
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if "#" in stripped:
            stripped = stripped.split("#", 1)[0].strip()
        line_no_strings = re.sub(r"(\"[^\"]*\"|\'[^\']*\')", '""', stripped)
        m = re.search(r"\b(eval|exec|compile)\s*\(", line_no_strings)
        if m:
            func = m.group(1)
            bugs.append(
                _bug(
                    "eval_usage",
                    "error",
                    loc,
                    fn,
                    f"{func}() usage — potential code injection vulnerability",
                    "CWE-95",
                    f"Remove {func}() or strictly validate input",
                )
            )
    return bugs


def _check_hardcoded_secret(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    for m in re.finditer(
        r'(password|passwd|secret|api_key|token|private_key)\s*[:=]\s*["\']([^"\']{8,})["\']',
        text,
        re.IGNORECASE,
    ):
        key, val = m.group(1), m.group(2)
        if val not in ("changeme", "your-", "degisti", "placeholder", "not-needed"):
            bugs.append(
                _bug(
                    "hardcoded_secret",
                    "error",
                    loc,
                    fn,
                    f"Hardcoded {key} detected",
                    "CWE-798",
                    "Use environment variables: os.getenv('{key.upper()}')",
                )
            )
    return bugs


def _check_assert(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    bugs = []
    for m in re.finditer(r"^\s*assert\s", text, re.MULTILINE):
        bugs.append(
            _bug(
                "assert_production",
                "info",
                loc,
                fn,
                "assert in non-test code (removed with python -O)",
                "CWE-617",
                "Replace with explicit if/raise for production validation",
            )
        )
        break  # one per function is enough
    return bugs


def _check_sql_injection(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """SQL injection: f-string veya % formatting ile SQL sorgusu."""
    bugs = []
    patterns = [
        (r'execute\s*\(\s*f["\']', "f-string in SQL execute"),
        (r"execute\s*\([^)]*%\s*", "% formatting in SQL execute"),
        (r'\.execute\s*\(\s*["\'][^"\']*\+', "string concat in SQL"),
    ]
    for pat, msg in patterns:
        if re.search(pat, text, re.IGNORECASE):
            bugs.append(
                _bug(
                    "sql_injection",
                    "error",
                    loc,
                    fn,
                    f"Potential SQL injection: {msg}",
                    "CWE-89",
                    "Use parameterized queries: cursor.execute(sql, params)",
                )
            )
            break
    return bugs


def _check_command_injection(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Command injection: shell=True veya kullanici girdisi ile subprocess."""
    bugs = []
    # String literal'lari temizle (kendi hata mesajlarimizi taramamak icin)
    clean = re.sub(r'(["\'])(?:(?!\1).)*?\1', '""', text)
    clean = re.sub(r'(["\'])(?:(?!\1).)*?\1', '""', clean)  # nested strings
    if re.search(r"shell\s*=\s*True", clean):
        bugs.append(
            _bug(
                "command_injection",
                "error",
                loc,
                fn,
                "subprocess with shell=True",
                "CWE-77",
                "Use shell=False with argument list",
            )
        )
    if re.search(r"os\.system\s*\(", clean):
        bugs.append(
            _bug(
                "command_injection",
                "error",
                loc,
                fn,
                "os.system() usage",
                "CWE-77",
                "Use subprocess.run() with shell=False",
            )
        )
    return bugs


def _check_repeated_subprocess(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """PERF-001 (CWE-400): Uzun omurlu surecte her cagrida subprocess baslatma.

    subprocess.run/Popen/check_output/check_call/call/getoutput: bir server/MCP/
    daemon icinde her istek/cagri yeni interpreter + import + baglanti maliyeti
    demektir. Kalici worker/pool kullanilirsa bu maliyet yalniz bir kez olusur.
    """
    bugs: List[Dict[str, Any]] = []
    n = len(
        re.findall(
            r"subprocess\.(?:run|Popen|check_output|check_call|call|getoutput)\s*\(",
            text,
        )
    )
    if n:
        bugs.append(
            _bug(
                "repeated_subprocess",
                "warning",
                loc,
                fn,
                f"subprocess cagrisi ({n} adet) — uzun omurlu surecte her cagrida "
                "interpreter+import maliyeti; kalici worker/pool degerlendir",
                "CWE-400",
                "Kalici worker subprocess'i (stdin/stdout) veya pool kullan; her cagrida "
                "yeni interpreter baslatma",
            )
        )
    return bugs


def _check_blocking_in_async(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """PERF-002 (CWE-401): Async/uzun omurlu context'te senkron bloklayici cagri.

    subprocess.run / time.sleep / senkron dosya I-O / senkron HTTP: event-loop'u
    (veya uzun omurlu cagri yolunu) bloklar. Non-blocking (asyncio, pool) tercih.
    """
    bugs: List[Dict[str, Any]] = []

    def _add(pattern: str, label: str) -> None:
        if re.search(pattern, text):
            bugs.append(
                _bug(
                    "blocking_in_async",
                    "warning",
                    loc,
                    fn,
                    f"Senkron bloklayici cagri: {label} — event-loop/cagri yolunu bloklar",
                    "CWE-401",
                    "Non-blocking kullanim: asyncio (create_subprocess_exec / "
                    "asyncio.sleep) veya calisma havuzu (thread pool)",
                )
            )

    # time.sleep — en guclu bloklayici sinyal (sync uyku).
    _add(r"\btime\.sleep\s*\(", "time.sleep()")
    # subprocess — blocking I/O (PERF-001 ile kesisir; burada bloklayici olarak).
    _add(r"\bsubprocess\.run\s*\(", "subprocess.run()")
    _add(r"\bsubprocess\.Popen\s*\(", "subprocess.Popen()")
    _add(r"\bsubprocess\.check_output\s*\(", "subprocess.check_output()")
    # Senkron HTTP istemcisi (async context'te bloklar).
    _add(
        r"\brequests\.(get|post|put|delete|head|patch)\s*\(",
        "requests.* (senkron HTTP)",
    )
    # Async context'te senkron dosya I-O (async def icinde open().read()).
    if re.search(r"async\s+def\s+\w+", text) and re.search(
        r"\bopen\s*\([^)]*\)\s*\.\s*read", text
    ):
        _add(r"\bopen\s*\(", "open().read() (senkron dosya I-O, async context)")
    return bugs


def _check_path_traversal(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Path traversal: kullanici girdisiyle dosya yolu olusturma."""
    bugs = []
    if re.search(r"os\.path\.join\s*\([^)]*request\.", text, re.IGNORECASE):
        bugs.append(
            _bug(
                "path_traversal",
                "error",
                loc,
                fn,
                "File path built from request data — path traversal risk",
                "CWE-22",
                "Validate and sanitize path with os.path.basename()",
            )
        )
    return bugs


def _check_race_condition(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Race condition: paylasilan state'e korumasiz erisim (singleton haric)."""
    bugs: list[Dict[str, Any]] = []
    # Singleton pattern: if X is None: X = ...  — bu race condition degil
    if re.search(r"if\s+\w+\s+is\s+None\s*:\s*\w+\s*=", text):
        return bugs
    if re.search(r"\bglobal\s+\w+", text) and not re.search(
        r"(Lock|RLock|Semaphore|threading\.)", text
    ):
        bugs.append(
            _bug(
                "race_condition",
                "info",
                loc,
                fn,
                "Global variable without thread synchronization",
                "CWE-362",
                "Use threading.Lock() to protect shared state",
            )
        )
    return bugs


def _check_deadlock_risk(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Deadlock: ic ice lock alma."""
    bugs = []
    clean = _strip_code(text)
    locks = re.findall(r"(?:Lock|RLock)\(\)", clean)
    if len(locks) >= 2:
        bugs.append(
            _bug(
                "deadlock_risk",
                "warning",
                loc,
                fn,
                "Multiple Lock acquisitions — potential deadlock",
                "CWE-833",
                "Ensure consistent lock ordering, use timeout",
            )
        )
    return bugs


def _check_nested_loop(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """O(n^2) nested loop tespiti — gercek ic ice dongu (3+ farkli seviye)."""
    bugs = []
    clean = _strip_code(text)
    lines = clean.split("\n")
    nest_levels = []
    for line in lines:
        stripped = line.strip()
        if re.search(r"for\s+\w+\s+in\s+(range\(|enumerate\(|\w+\[)", stripped):
            indent = len(line) - len(line.lstrip())
            nest_levels.append(indent)
    # 3+ farkli seviye: gercek O(n^2) riski
    if len(set(nest_levels)) >= 3:
        bugs.append(
            _bug(
                "nested_loop_On2",
                "info",
                loc,
                fn,
                "Multiple nesting levels detected — O(n^2) complexity possible",
                "CWE-1173",
                "Consider flattening or using dict/set for O(1) lookup",
            )
        )
    return bugs


def _check_regex_dos(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Potentially unsafe regex — catastrophic backtracking risk."""
    bugs: list[Dict[str, Any]] = []
    dangerous_patterns = [
        r"\([^)]*\)\{",
        r"\([^)]*\)\*",
        r"\([^)]*\)\+",
        r"\([^)]*\)\?\*",
        r"\([^)]*\)\?\+",
        r"\.\*\.\*",
        r"\.\+\.\+",
        r"\([^()]*\)\([^()]*\)\*",
    ]
    for pat in dangerous_patterns:
        if re.search(pat, text):
            bugs.append(
                _bug(
                    "regex_dos",
                    "info",
                    loc,
                    fn,
                    "Potentially unsafe regex — catastrophic backtracking risk",
                    "CWE-1333",
                    "Use atomic grouping or possessive quantifiers, or limit input length",
                )
            )
            break
    return bugs


def _check_yoda_condition(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Yoda condition — if None == x instead of if x is None."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    yoda_patterns = [
        r"if\s+None\s*(?:==|!=)\s*\w+",
        r"if\s+True\s*(?:==|!=)\s*\w+",
        r"if\s+False\s*(?:==|!=)\s*\w+",
    ]
    for pat in yoda_patterns:
        if re.search(pat, clean):
            bugs.append(
                _bug(
                    "yoda_condition",
                    "info",
                    loc,
                    fn,
                    "Yoda condition detected — reduces readability",
                    "CWE-000",
                    "Use 'if x is None:' or 'if x == value:' (normal order)",
                )
            )
            break
    return bugs


def _check_thread_leak(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Thread created without join/daemon."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    if re.search(r"threading\.\s*Thread\s*\(", clean):
        if not re.search(r"\.join\(\)", clean) and not re.search(
            r"\.daemon\s*=", clean
        ):
            bugs.append(
                _bug(
                    "thread_leak",
                    "warning",
                    loc,
                    fn,
                    "Thread created without .join() or daemon flag — possible thread leak",
                    "CWE-404",
                    "Call t.join() or set t.daemon = True",
                )
            )
    return bugs


def _check_connection_leak(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Network connection without explicit close."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    conn_patterns = [
        r"smtplib\.\s*SMTP\s*\(",
        r"poplib\.\s*POP3\s*\(",
        r"imaplib\.\s*IMAP4\s*\(",
        r"socket\.\s*socket\s*\(",
        r"urllib\.\s*request\.\s*urlopen\s*\(",
        r"requests\.\s*(?:get|post|put|delete|patch)\s*\(",
    ]
    for pat in conn_patterns:
        if re.search(pat, clean):
            if not re.search(r"\.close\(\)", clean) and "with " not in clean:
                bugs.append(
                    _bug(
                        "connection_leak",
                        "warning",
                        loc,
                        fn,
                        "Network connection without explicit close — connection leak",
                        "CWE-404",
                        "Use context manager or ensure .close() in finally block",
                    )
                )
                break
    return bugs


def _check_unclosed_iterator(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Generator/iterator not closed (e.g., open() in generator expression)."""
    bugs: list[Dict[str, Any]] = []
    if re.search(
        r"(?:sum|list|set|dict|tuple|max|min|sorted)\s*\(.*(?:open|re\.finditer)\s*\(",
        text,
    ):
        if not re.search(r"\.close\(\)", text) and "with " not in text:
            bugs.append(
                _bug(
                    "unclosed_iterator",
                    "warning",
                    loc,
                    fn,
                    "Iterator from open()/finditer not closed — resource leak",
                    "CWE-772",
                    "Use context manager: with open(f) as fh: result = sum(...)",
                )
            )
    return bugs


def _check_type_confusion(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """isinstance check missing before type-specific op on variable of uncertain type."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)

    # External source patterns — assign to a variable:  var = request.args[...]
    external_source_patterns = [
        r"(?P<var>\w+)\s*=\s*request\.\s*(?:args|form|json|data)\s*(?:\[[^\]]+\]|\.get\s*\()",
        r"(?P<var>\w+)\s*=\s*input\s*\(",
        r"(?P<var>\w+)\s*=\s*json\.loads\s*\(",
        r"(?P<var>\w+)\s*=\s*sys\.argv",
    ]

    # Collect variables assigned from uncertain sources
    uncertain_vars: set[str] = set()
    for pat in external_source_patterns:
        for m in re.finditer(pat, clean):
            uncertain_vars.add(m.group("var"))

    # Also check function parameters that come from external sources
    # e.g., def handler(request): data = request.args["x"]
    # The parameter itself is uncertain if it's used as external source
    for pat in [r"def\s+\w+\s*\(\s*(?P<param>\w+)\s*\)"]:
        for m in re.finditer(pat, clean):
            param = m.group("param")
            # If this parameter is used to access external data
            if re.search(
                rf"\b{re.escape(param)}\b\.\s*(?:args|form|json|data)\b", clean
            ):
                uncertain_vars.add(param)

    if not uncertain_vars:
        return bugs

    # Type-specific operations: .varname() on uncertain variable
    type_ops = [
        (r"\.extend\s*\(", "extend"),
        (r"\.items\s*\(\)", "items"),
        (r"\.keys\s*\(\)", "keys"),
        (r"\.values\s*\(\)", "values"),
        (r"\.strip\s*\(\)", "strip"),
        (r"\.split\s*\(\)", "split"),
        (r"\.lower\s*\(\)", "lower"),
        (r"\.upper\s*\(\)", "upper"),
    ]

    # Check if isinstance is used for any uncertain variable
    has_isinstance = bool(re.search(r"isinstance\s*\(", clean))

    if has_isinstance:
        return bugs

    # For each uncertain variable, check if type-specific ops are used on it
    for var in uncertain_vars:
        var_pat = rf"\b{re.escape(var)}\b"
        for op_pat, op_name in type_ops:
            # Match: var.method() — op_pat already starts with \.
            if re.search(rf"{var_pat}\s*{op_pat}", clean):
                bugs.append(
                    _bug(
                        "type_confusion",
                        "warning",
                        loc,
                        fn,
                        f"Type-specific operation ({op_name}) on uncertain variable '{var}' without isinstance check",
                        "CWE-000",
                        f"Add isinstance({var}, expected_type) guard before {op_name}()",
                    )
                )
                break
    return bugs


def _check_none_check_missing(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Attribute access without None check (x is None followed by x.attr)."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    if re.search(r"if\s+\w+\s+is\s+None\s*:", clean):
        var_matches = re.findall(r"if\s+(\w+)\s+is\s+None\s*:", clean)
        for var in var_matches:
            if re.search(rf"\b{var}\s*\.\s*\w+", clean):
                bugs.append(
                    _bug(
                        "none_check_missing",
                        "warning",
                        loc,
                        fn,
                        f"'{var}' checked against None but attribute accessed without guard",
                        "CWE-000",
                        f"Add None check before accessing {var}'s attributes",
                    )
                )
                break
    return bugs


def _check_unnecessary_copy(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Unnecessary list/dict copy in loop."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    copy_patterns = [
        r"for\s+\w+\s+in\s+\w+\[\s*\]\s*:",
        r"for\s+\w+\s+in\s+list\s*\(\s*\w+\s*\)\s*:",
        r"for\s+\w+\s+in\s+dict\s*\(\s*\w+\s*\)\s*:",
    ]
    for pat in copy_patterns:
        if re.search(pat, clean):
            bugs.append(
                _bug(
                    "unnecessary_copy",
                    "info",
                    loc,
                    fn,
                    "Unnecessary copy of collection in loop — wastes memory",
                    "CWE-1173",
                    "Iterate directly: for item in collection:",
                )
            )
            break
    return bugs


def _check_unprotected_shared(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Shared state access without synchronization."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    has_global = bool(re.search(r"\bglobal\s+\w+", clean))
    has_lock = bool(re.search(r"(Lock|RLock|Semaphore|Condition|threading\.)", clean))
    if has_global and not has_lock:
        vars_list = re.findall(r"\bglobal\s+(\w+)", clean)
        for v in vars_list:
            if re.search(rf"\b{v}\s*[\+\-*/]=", clean) or re.search(
                rf"\b{v}\s*=\s*[^=]", clean
            ):
                bugs.append(
                    _bug(
                        "unprotected_shared",
                        "info",
                        loc,
                        fn,
                        f"Shared variable '{v}' modified without synchronization",
                        "CWE-362",
                        f"Protect '{v}' with a Lock: with lock: {v} = ...",
                    )
                )
                break
    return bugs


def _check_god_function_lines(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Function exceeds 200 lines."""
    bugs: list[Dict[str, Any]] = []
    lines = text.split("\n")
    code_lines = [ln for ln in lines if ln.strip() and not ln.strip().startswith("#")]
    if len(code_lines) > 200:
        bugs.append(
            _bug(
                "god_function_lines",
                "warning",
                loc,
                fn,
                f"Function exceeds 200 lines ({len(code_lines)} lines) — god function",
                "CWE-000",
                "Split into smaller, focused functions",
            )
        )
    return bugs


def _check_deep_nesting_critical(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Control flow nesting depth exceeds 4 levels (if/for/while/with/try/except)."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)

    # Use AST to count actual control flow nesting
    tree = _get_ast(clean)
    if tree:
        max_depth = _compute_nesting_depth(tree)
        if max_depth > 4:
            bugs.append(
                _bug(
                    "deep_nesting_critical",
                    "error",
                    loc,
                    fn,
                    f"Control flow nesting depth exceeds 4 levels ({max_depth} levels) — critical readability",
                    "CWE-000",
                    "Extract nested blocks into separate functions, use early returns",
                )
            )
            return bugs

    # Regex fallback: count control flow keyword indentation levels
    lines = clean.split("\n")
    nesting_kw = re.compile(r"^\s*(?:if\s|for\s|while\s|with\s|try\s*:\s*$|except\s)")
    indent_levels: set[int] = set()
    for line in lines:
        if not line.strip() or line.strip().startswith("#"):
            continue
        if nesting_kw.match(line):
            indent = len(line) - len(line.lstrip())
            indent_levels.add(indent)
    depth = len(indent_levels)
    if depth > 4:
        bugs.append(
            _bug(
                "deep_nesting_critical",
                "error",
                loc,
                fn,
                f"Control flow nesting depth exceeds 4 levels ({depth} levels) — critical readability",
                "CWE-000",
                "Extract nested blocks into separate functions, use early returns",
            )
        )
    return bugs


def _compute_nesting_depth(node: ast.AST) -> int:
    """Compute maximum control flow nesting depth from AST."""
    nesting_nodes = (ast.If, ast.For, ast.While, ast.With, ast.Try)

    def _walk_depth(n: ast.AST, depth: int) -> int:
        if isinstance(n, nesting_nodes):
            depth += 1
        max_d = depth
        for child in ast.iter_child_nodes(n):
            max_d = max(max_d, _walk_depth(child, depth))
        return max_d

    return _walk_depth(node, 0)


def _check_broad_except_critical(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Too broad exception handling."""
    if any(log_kw in text for log_kw in ("logger.", "logging.", "LOG.")):
        return []
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    broad_catches = re.findall(r"\bexcept\s+[\w,\s]+\s*:", clean)
    for catch in broad_catches:
        exceptions = [
            e.strip() for e in catch.replace("except ", "").rstrip(":").split(",")
        ]
        if len(exceptions) >= 3:
            bugs.append(
                _bug(
                    "broad_except_critical",
                    "warning",
                    loc,
                    fn,
                    f"Too broad exception handling: {len(exceptions)} exceptions in one handler",
                    "CWE-396",
                    "Split into separate handlers for each exception type",
                )
            )
            break
    return bugs


def _check_missing_return(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """Function with multiple return paths may miss one."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    if not re.search(r"^\s*def\s+", clean, re.MULTILINE):
        return bugs
    lines = clean.split("\n")
    return_lines = []
    for i, line in enumerate(lines):
        if re.search(r"\breturn\b", line):
            return_lines.append((i, line))
    if len(return_lines) < 2:
        return bugs
    if_count = len(re.findall(r"^\s*if\s+", clean, re.MULTILINE))
    if if_count < 2:
        return bugs
    has_fallback = False
    for _, line in return_lines:
        stripped = line.lstrip()
        if not re.match(r"if\s+", stripped) and not re.match(r"elif\s+", stripped):
            has_fallback = True
    if not has_fallback:
        bugs.append(
            _bug(
                "missing_return",
                "warning",
                loc,
                fn,
                f"Function has {len(return_lines)} return paths but no fallback — may return None unexpectedly",
                "CWE-000",
                "Add a default return at the end of the function",
            )
        )
    return bugs


def _check_unchecked_input(text: str, fn: str, loc: str) -> List[Dict[str, Any]]:
    """User input used without validation."""
    bugs: list[Dict[str, Any]] = []
    clean = _strip_code(text)
    input_patterns = [
        (r"\binput\s*\(", "input()"),
        (r"request\.\s*(?:args|form|json|data)\s*\[", "request.args/form"),
        (
            r"request\.\s*(?:args|form|json|data)\s*\.get\s*\(",
            "request.args.form.get()",
        ),
    ]
    for pat, source in input_patterns:
        if re.search(pat, clean):
            has_validation = any(
                kw in clean
                for kw in [
                    "isinstance(",
                    "validate",
                    "check",
                    "sanitize",
                    "escape",
                    "int(",
                    "float(",
                    "str(",
                    "if not ",
                    "if len(",
                    "raise ValueError",
                    "raise TypeError",
                    "assert ",
                ]
            )
            if not has_validation:
                bugs.append(
                    _bug(
                        "unchecked_input",
                        "warning",
                        loc,
                        fn,
                        f"User input from {source} used without validation",
                        "CWE-20",
                        "Validate input: check type, length, format before use",
                    )
                )
                break
    return bugs


def _bug(
    rule: str,
    severity: str,
    location: str,
    function: str,
    message: str,
    cwe: str,
    fix: str,
) -> Dict[str, Any]:
    return {
        "rule": rule,
        "severity": severity,
        "location": location,
        "function": function,
        "message": message,
        "cwe": cwe,
        "fix": fix,
    }


# ------------------------------------------------------------------
# Faz A.3: Bug History Tracking
# ------------------------------------------------------------------


class BugHistory:
    """Gecmis bug taramalarini takip eder, trend analizi yapar."""

    def __init__(self, history_path: str = "./data/bug_history.json") -> None:
        self.path = history_path
        self.entries = self._load()

    def _load(self) -> List[Dict[str, Any]]:
        """Geçmiş bug kayıtlarını JSON'dan yükle."""
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return json.load(f)  # type: ignore[no-any-return]
        except Exception as e:
            logger.debug(f"Bug history could not be loaded: {e}", exc_info=True)
            return []

    def save_scan(self, bugs: List[Dict[str, Any]]) -> None:
        """Bir tarama sonucunu gecmise ekle."""
        from datetime import datetime

        entry: Dict[str, Any] = {
            "timestamp": datetime.now().isoformat(),
            "total": len(bugs),
            "by_severity": {
                s: len([b for b in bugs if b.get("severity") == s])
                for s in ("error", "warning", "info")
            },
            "by_rule": {},
        }
        for b in bugs:
            rule = b.get("rule", "unknown")
            entry["by_rule"][rule] = entry["by_rule"].get(rule, 0) + 1
        self.entries.append(entry)
        if len(self.entries) > 50:
            self.entries = self.entries[-50:]
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.entries, f, indent=2)

    def get_trend(self) -> Dict[str, Any]:
        """Bug trendi: artiyor mu azaliyor mu?"""
        if len(self.entries) < 2:
            return {"status": "Yetersiz veri", "samples": len(self.entries)}
        first = self.entries[0]["total"]
        last = self.entries[-1]["total"]
        delta = last - first
        trend = (
            "📈 Artiyor" if delta > 2 else "📉 Azaliyor" if delta < -2 else "➡️ Stabil"
        )
        errors_first = self.entries[0].get("by_severity", {}).get("error", 0)
        errors_last = self.entries[-1].get("by_severity", {}).get("error", 0)
        return {
            "samples": len(self.entries),
            "first_total": first,
            "last_total": last,
            "delta": delta,
            "trend": trend,
            "first_errors": errors_first,
            "last_errors": errors_last,
            "first_date": self.entries[0]["timestamp"][:10],
            "last_date": self.entries[-1]["timestamp"][:10],
        }
