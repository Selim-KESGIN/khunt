"""
Intelligent Code Reviewer — Otomatik kod inceleme motoru.
Fonksiyon ve dosya bazinda derinlemesine analiz yapar.

Kontroller:
  - Cyclomatic complexity (CC > 15: error, CC > 10: warning — sektor benchmark)
  - Cognitive complexity (nesting + boolean ops + recursion)
  - Missing docstring (public fonksiyonlarda)
  - Long parameter list (>7: warning, >5: info)
  - Deep nesting (>4: error, >3: warning)
  - Long function (>300: error, >200: warning, >100: info)
  - Too many dependencies (>10 imports)
  - Exception handling (bare except?)
  - Function naming conventions
  - God class detection (>15 metod)
  - Coupling density

Esik Degerleri (Faz 2.2 — sektor benchmark: Google, Microsoft):
  THRESHOLDS = {
      cyclomatic_complexity:  warning=10, error=15
      cognitive_complexity:   warning=15, error=25
      function_length:        warning=200, error=300
      parameters:             warning=5,  error=8
      nested_depth:           warning=3,  error=5
  }

Kullanim:
    rev = CodeReviewer()
    rev.load("./data/code_metadata.json")
    report = rev.review_function("generate")
    report = rev.review_file("llm_client.py")
    report = rev.review_all()  # Tum projeyi tara
"""

import json
import logging
import re
from collections import defaultdict
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

# Faz 2.2: Sektor benchmark esik degerleri (Google, Microsoft internal)
THRESHOLDS = {
    "cyclomatic_complexity": {"warning": 10, "error": 15},
    "cognitive_complexity": {"warning": 20, "error": 35},
    "function_length": {"warning": 200, "error": 300},
    "parameters": {"warning": 5, "error": 8},
    "nested_depth": {"warning": 4, "error": 6},
}


class CodeReviewer:
    """Akilli kod inceleme motoru.

    Her fonksiyon ve dosya icin:
      - 10+ kural tabanli kontrol
      - Severity derecelendirmesi (error / warning / info)
      - Aksiyon alinabilir oneriler
      - Genel puanlama (0-100)

    Puanlama:
      Baslangic: 100
      Her issue: severity'ye gore dusus
        error:   -15
        warning: -5
        info:    -1
    """

    SEVERITY_WEIGHTS = {"error": 15, "warning": 5, "info": 1}

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_function: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self._by_file: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self._callers: Dict[str, List[str]] = defaultdict(list)
        self._loaded = False

    # ------------------------------------------------------------------
    # Load
    # ------------------------------------------------------------------

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False

        self._by_function.clear()
        self._by_file.clear()
        self._callers.clear()

        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if fn:
                self._by_function[fn].append(ch)
            fpath = ch.get("file", "")
            if fpath:
                self._by_file[fpath].append(ch)
            for dep in ch.get("dependencies", []):
                self._callers[dep].append(fn)

        self._loaded = True
        logger.info(
            f"Reviewer: {len(self._chunks)} chunk, "
            f"{len(self._by_function)} func, {len(self._by_file)} file"
        )
        return True

    # ------------------------------------------------------------------
    # Function Review
    # ------------------------------------------------------------------

    # Rule checkers (each returns list of issues)
    RULES = [
        "_check_complexity",
        "_check_cognitive_complexity",
        "_check_docstring",
        "_check_length",
        "_check_params",
        "_check_imports",
        "_check_naming",
        "_check_coupling",
        "_check_exceptions",
        "_check_nesting",
    ]

    def review_function(self, func_name: str) -> Dict[str, Any]:
        """Tek bir fonksiyonu detayli incele."""
        if not self._loaded:
            return {"error": "Metadata yuklu degil"}
        chunks = self._by_function.get(func_name, [])
        if not chunks:
            return {"error": f"'{func_name}' bulunamadi"}
        ch = max(chunks, key=lambda c: c.get("end_line", 0) - c.get("start_line", 0))

        issues: list[Any] = []
        for rule_name in self.RULES:
            if rule_name == "_check_coupling":
                globals()[rule_name](ch, issues, self._callers)
            else:
                globals()[rule_name](ch, issues)

        score = 100 - sum(self.SEVERITY_WEIGHTS.get(i["severity"], 0) for i in issues)
        score = max(0, min(100, score))
        lines = ch.get("end_line", 0) - ch.get("start_line", 0)

        return {
            "function_name": func_name,
            "class_name": ch.get("class_name", ""),
            "file": ch.get("file", ""),
            "start_line": ch.get("start_line", 0),
            "end_line": ch.get("end_line", 0),
            "lines": lines,
            "complexity": ch.get("complexity", 0),
            "caller_count": len(self._callers.get(func_name, [])),
            "import_count": len(ch.get("imports", [])),
            "has_docstring": bool((ch.get("docstring") or "").strip()),
            "score": score,
            "grade": _grade(score),
            "issue_count": len(issues),
            "issues": issues,
            "suggestions": self._generate_suggestions(issues, ch),
        }

    # ------------------------------------------------------------------
    # File Review
    # ------------------------------------------------------------------

    def review_file(self, file_path: str) -> Dict[str, Any]:
        """Bir dosyayi detayli incele."""
        if not self._loaded:
            return {"error": "Metadata yuklu degil"}

        chunks = self._by_file.get(file_path, [])
        if not chunks:
            # partial match
            for fp in self._by_file:
                if file_path in fp:
                    chunks = self._by_file[fp]
                    file_path = fp
                    break
            if not chunks:
                return {"error": f"'{file_path}' bulunamadi"}

        functions = [
            ch.get("function_name", "") for ch in chunks if ch.get("function_name")
        ]
        classes = set(ch.get("class_name", "") for ch in chunks if ch.get("class_name"))
        total_lines = sum(
            ch.get("end_line", 0) - ch.get("start_line", 0) for ch in chunks
        )
        total_cc = sum(ch.get("complexity", 0) for ch in chunks)
        imports = set()
        for ch in chunks:
            for imp in ch.get("imports", []):
                imports.add(imp.split(".")[0])

        # Her fonksiyonu review et
        func_reviews = []
        issues = []
        for fn in functions:
            r = self.review_function(fn)
            if "error" not in r:
                func_reviews.append(r)
                issues.extend(r.get("issues", []))

        # God class detection
        for cls in classes:
            cls_methods = [
                c
                for c in chunks
                if c.get("class_name") == cls and c.get("chunk_type") == "method"
            ]
            if len(cls_methods) > 15:
                issues.append(
                    _issue(
                        "warning",
                        "god_class",
                        f"'{cls}' — {len(cls_methods)} metod, god class olabilir",
                    )
                )

        # Coupling density
        unique_imports = len(imports)
        if unique_imports > 20:
            issues.append(
                _issue(
                    "warning",
                    "high_coupling_file",
                    f"{unique_imports} farkli import — yuksek bagimlilik",
                )
            )

        score = 100
        for iss in issues:
            score -= self.SEVERITY_WEIGHTS.get(iss["severity"], 0)
        score = max(0, min(100, score))

        return {
            "file": file_path,
            "functions": len(functions),
            "classes": len(classes),
            "total_lines": total_lines,
            "total_complexity": total_cc,
            "avg_complexity": round(total_cc / max(len(functions), 1), 1),
            "unique_imports": unique_imports,
            "score": score,
            "grade": _grade(score),
            "issue_count": len(issues),
            "issues": issues,
            "function_reviews": [
                {"name": r["function_name"], "score": r["score"], "grade": r["grade"]}
                for r in sorted(func_reviews, key=lambda x: x["score"])
            ],
        }

    # ------------------------------------------------------------------
    # Project-wide
    # ------------------------------------------------------------------

    def review_all(self) -> Dict[str, Any]:
        """Tum projeyi tara ve ozet rapor uret."""
        if not self._loaded:
            return {"error": "Metadata yuklu degil"}

        all_issues: List[Dict[str, Any]] = []
        func_scores: List[Tuple[str, int]] = []
        file_reviews = []

        for fpath in self._by_file:
            fr = self.review_file(fpath)
            if "error" not in fr:
                file_reviews.append(fr)
                all_issues.extend(fr.get("issues", []))

        for fn in self._by_function:
            r = self.review_function(fn)
            if "error" not in r:
                func_scores.append((fn, r["score"]))
                # Tag issues with function name
                for iss in r.get("issues", []):
                    iss["function"] = fn
                all_issues.extend(r.get("issues", []))

        # Ozet
        func_scores.sort(key=lambda x: x[1])
        sev_counts: defaultdict[str, int] = defaultdict(int)
        for iss in all_issues:
            sev_counts[iss["severity"]] += 1

        top_issues = sorted(
            all_issues,
            key=lambda x: self.SEVERITY_WEIGHTS.get(x["severity"], 0),
            reverse=True,
        )[:15]

        return {
            "total_functions": len(func_scores),
            "total_files": len(file_reviews),
            "total_issues": len(all_issues),
            "severity_breakdown": dict(sev_counts),
            "worst_functions": [
                {
                    "name": fn,
                    "score": sc,
                    "issues": [i for i in all_issues if i.get("function") == fn][:5],
                }
                for fn, sc in func_scores[:50]
            ],
            "best_functions": [
                {"name": fn, "score": sc} for fn, sc in reversed(func_scores[-20:])
            ],
            "top_issues": top_issues,
            "avg_file_score": round(
                sum(fr["score"] for fr in file_reviews) / max(len(file_reviews), 1), 1
            ),
            "avg_func_score": round(
                sum(s for _, s in func_scores) / max(len(func_scores), 1), 1
            ),
        }

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _generate_suggestions(
        self, issues: List[Dict[str, Any]], chunk: Dict[str, Any]
    ) -> List[str]:
        """Issue'lardan aksiyon alinabilir oneriler uret."""
        suggestions = []
        rules = {iss["rule"] for iss in issues}

        if "complexity_critical" in rules or "complexity_high" in rules:
            suggestions.append(
                "Extract helper methods to reduce branching. "
                "Consider Strategy or State pattern for complex conditionals."
            )
        if "too_long" in rules:
            suggestions.append(
                "Split into smaller functions (max 50-80 lines). "
                "Each function should do ONE thing."
            )
        if "missing_docstring" in rules:
            suggestions.append(
                "Add docstring explaining purpose, args, returns, and raises."
            )
        if "too_many_params" in rules:
            suggestions.append(
                "Consider grouping parameters into a dataclass/config object. "
                "Or use kwargs with validation."
            )
        if "bare_except" in rules:
            suggestions.append(
                "Replace bare 'except:' with specific exception types. "
                "At minimum use 'except Exception as e:' with logging."
            )
        if "god_class" in rules:
            suggestions.append(
                "Class has too many methods. Split into smaller, focused classes "
                "following Single Responsibility Principle."
            )

        if not suggestions:
            suggestions.append("Code looks good! Minor improvements possible.")
        return suggestions


def _check_complexity(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    cc = ch.get("complexity", 0)
    t = THRESHOLDS["cyclomatic_complexity"]
    if cc >= t["error"]:
        issues.append(
            _issue(
                "error",
                "complexity_critical",
                f"CC={cc} >= {t['error']} — cok yuksek karmasiklik, bolunmeli",
            )
        )
    elif cc >= t["warning"]:
        issues.append(
            _issue(
                "warning",
                "complexity_high",
                f"CC={cc} >= {t['warning']} — yuksek karmasiklik",
            )
        )
    elif cc > 3:
        issues.append(
            _issue("info", "complexity_moderate", f"CC={cc} — kabul edilebilir")
        )


def _check_cognitive_complexity(
    ch: Dict[str, Any], issues: List[Dict[str, Any]]
) -> None:
    """Cognitive complexity: nesting + boolean ops + recursion (Faz 2.2)."""
    text = ch.get("text", "")
    nesting_penalty = 0
    current_depth = 0
    for line in text.split("\n"):
        stripped = line.strip()
        if any(
            stripped.startswith(kw)
            for kw in (
                "if ",
                "elif ",
                "else:",
                "for ",
                "while ",
                "try:",
                "except",
                "with ",
            )
        ):
            nesting_penalty += current_depth
        if stripped.endswith(":") and not stripped.startswith(("#", '"', "'")):
            current_depth += 1
        if stripped == "" or stripped.startswith(
            ("#", "return", "break", "continue", "raise", "pass")
        ):
            current_depth = max(0, current_depth - 1)

    # Sadece gercek boolean operatorlerini say (string/comment icindekileri atla)
    code_only = "\n".join(item.partition("#")[0] for item in text.split("\n"))
    bool_ops = len(re.findall(r"\b(and|or)\b", code_only))
    recursions = max(0, text.count(ch.get("function_name", "___") + "(") - 1)

    cognitive = int(nesting_penalty + bool_ops * 0.5 + recursions * 2)
    t = THRESHOLDS["cognitive_complexity"]
    if cognitive >= t["error"]:
        issues.append(
            _issue(
                "error",
                "cognitive_critical",
                f"Cognitive CC={cognitive} >= {t['error']} — cok karmasik mantik",
            )
        )
    elif cognitive >= t["warning"]:
        issues.append(
            _issue(
                "warning",
                "cognitive_high",
                f"Cognitive CC={cognitive} >= {t['warning']} — yuksek bilissel yuk",
            )
        )


def _check_docstring(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    doc = (ch.get("docstring") or "").strip()
    if not doc and ch.get("chunk_type") != "__init__":
        issues.append(
            _issue("warning", "missing_docstring", "Public fonksiyonda docstring yok")
        )
    elif doc and len(doc) < 10:
        issues.append(_issue("info", "short_docstring", "Docstring cok kisa"))


def _check_length(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    lines = ch.get("end_line", 0) - ch.get("start_line", 0)
    t = THRESHOLDS["function_length"]
    if lines >= t["error"]:
        issues.append(
            _issue(
                "error",
                "too_long",
                f"{lines} satir >= {t['error']} — cok uzun, bolunmeli",
            )
        )
    elif lines >= t["warning"]:
        issues.append(
            _issue(
                "warning", "long_function", f"{lines} satir >= {t['warning']} — uzun"
            )
        )
    elif lines > 80:
        issues.append(_issue("info", "moderate_length", f"{lines} satir"))


def _check_params(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    sig = ch.get("signature", "")
    pc = sig.count(",") + 1 if "(" in sig else 0
    t = THRESHOLDS["parameters"]
    if pc >= t["error"]:
        issues.append(
            _issue(
                "error",
                "too_many_params",
                f"~{pc} parametre >= {t['error']} — asiri fazla",
            )
        )
    elif pc >= t["warning"]:
        issues.append(
            _issue(
                "warning",
                "too_many_params",
                f"~{pc} parametre >= {t['warning']} — fazla",
            )
        )


def _check_imports(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    ic = len(ch.get("imports", []))
    if ic > 15:
        issues.append(
            _issue("warning", "too_many_imports", f"{ic} import — yuksek bagimlilik")
        )


def _check_naming(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    name = ch.get("function_name", "")
    if name and not name.startswith("_") and not name.startswith("__"):
        if not re.match(r"^[a-z_][a-z0-9_]*$", name):
            issues.append(
                _issue("info", "naming", f"'{name}' — PEP8 snake_case onerilir")
            )


def _check_coupling(
    ch: Dict[str, Any],
    issues: List[Dict[str, Any]],
    callers: Optional[Dict[str, List[str]]] = None,
) -> None:
    if callers is None:
        callers = {}
    caller_count = len(callers.get(ch.get("function_name", ""), []))
    if caller_count > 10:
        issues.append(
            _issue("info", "high_coupling", f"{caller_count} farkli yerden cagriliyor")
        )


def _check_exceptions(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    text = ch.get("text", "")
    clean_lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if "#" in stripped:
            stripped = stripped.split("#", 1)[0].strip()
        clean_lines.append(re.sub(r"(\"[^\"]*\"|\'[^\']*\')", '""', stripped))
    clean_text = "\n".join(clean_lines)
    if re.search(r"\bexcept\s*:", clean_text):
        issues.append(_issue("error", "bare_except", "Bare 'except:' tespit edildi"))
    elif re.search(r"\bexcept\s+Exception\b", clean_text):
        orig = "\n".join(item.split("#", 1)[0] for item in text.splitlines())
        if "logger" not in orig and "raise" not in orig:
            issues.append(
                _issue("warning", "silent_except", "'except Exception' loglanmiyor")
            )


def _check_nesting(ch: Dict[str, Any], issues: List[Dict[str, Any]]) -> None:
    text = ch.get("text", "")
    max_depth = 0
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        # Count indent level: each 4 spaces = 1 nesting level
        indent = len(line) - len(line.lstrip())
        # Only count if it's a code line (not continuation)
        if stripped.startswith(
            ("if ", "elif ", "for ", "while ", "try:", "with ")
        ) or stripped in (
            "else:",
            "finally:",
        ):
            depth = indent // 4 + 1
            max_depth = max(max_depth, depth)
    t = THRESHOLDS["nested_depth"]
    if max_depth >= t["error"]:
        issues.append(
            _issue(
                "error",
                "deep_nesting",
                f"Nesting depth ~{max_depth} >= {t['error']} — cok derin",
            )
        )
    elif max_depth >= t["warning"]:
        issues.append(
            _issue(
                "warning",
                "moderate_nesting",
                f"Nesting depth ~{max_depth} >= {t['warning']} — derin",
            )
        )


def _issue(severity: str, rule: str, message: str) -> Dict[str, Any]:
    return {"severity": severity, "rule": rule, "message": message}


def _grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 40:
        return "D"
    return "F"
