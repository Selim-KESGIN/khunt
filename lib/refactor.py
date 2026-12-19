"""
Smart Refactoring Engine — Somut iyilestirme onerileri.
Reviewer tarafindan tespit edilen sorunlara karsi aksiyon alinabilir
refactoring onerileri uretir.

Refactoring tipleri:
  - extract_method: Uzun/karmasik fonksiyonu bol
  - reduce_params:  Parametre sayisini azalt (dataclass ile)
  - add_docstring:  Eksik docstring icin taslak
  - add_error_handling: try/except blogu ekle
  - rename_function: PEP8 uyumlu isim oner
  - split_class:     God class'i bol

Kullanim:
    engine = RefactorEngine()
    engine.load("./data/code_metadata.json")
    suggestions = engine.analyze("long_function_name")
    for s in suggestions:
        print(s.before)   # Mevcut kod (ilk 20 satir)
        print(s.after)    # Onerilen refactor
        print(s.explanation)
"""

import json
import logging
import re
from collections import defaultdict
from dataclasses import dataclass
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


@dataclass
class RefactorSuggestion:
    """Tek bir refactoring onerisi."""

    type: str  # extract_method, reduce_params, ...
    title: str  # Baslik
    severity: str  # error / warning / info
    location: str  # file:line
    function_name: str
    before: str  # Mevcut kod snippet'i
    after: str  # Onerilen kod
    explanation: str  # Neden?
    effort: str  # "low" / "medium" / "high"


class RefactorEngine:
    """Akilli refactoring motoru.

    10 kural tabanli refactoring stratejisi:
    Her biri icin before/after kod ornegi ve aciklama uretir.
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_file: Dict[str, list[Any]] = defaultdict(list)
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
        self._by_file.clear()
        for ch in self._chunks:
            self._by_file[ch.get("file", "")].append(ch)
        self._loaded = True
        return True

    # ------------------------------------------------------------------
    # Analysis
    # ------------------------------------------------------------------

    def analyze(self, func_name: str) -> List[RefactorSuggestion]:
        """Bir fonksiyon icin tum refactoring onerilerini uret."""
        chunk = None
        for ch in self._chunks:
            if ch.get("function_name") == func_name:
                chunk = ch
                break
        if not chunk:
            return []

        suggestions = []
        suggestions.extend(self._check_extract_method(chunk))
        suggestions.extend(self._check_reduce_params(chunk))
        suggestions.extend(self._check_add_docstring(chunk))
        suggestions.extend(self._check_error_handling(chunk))
        suggestions.extend(self._check_naming(chunk))
        suggestions.extend(self._check_early_return(chunk))
        return suggestions

    def analyze_file(self, file_path: str) -> List[RefactorSuggestion]:
        """Bir dosyadaki tum fonksiyonlari analiz et."""
        chunks = self._by_file.get(file_path, [])
        if not chunks:
            for fp in self._by_file:
                if file_path in fp:
                    chunks = self._by_file[fp]
                    break
        suggestions = []
        for ch in chunks:
            fn = ch.get("function_name", "")
            if fn:
                suggestions.extend(self.analyze(fn))
        return suggestions

    def analyze_all(self) -> List[RefactorSuggestion]:
        """Tum projeyi tara."""
        all_suggestions = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if fn:
                all_suggestions.extend(self.analyze(fn))
        all_suggestions.sort(
            key=lambda s: {"error": 0, "warning": 1, "info": 2}.get(s.severity, 3)
        )
        return all_suggestions

    # ------------------------------------------------------------------
    # LLM-Powered Refactoring
    # ------------------------------------------------------------------

    def analyze_with_llm(self, func_name: str) -> List[RefactorSuggestion]:
        """LLM destekli refactoring onerileri uret."""
        chunk = None
        for ch in self._chunks:
            if ch.get("function_name") == func_name:
                chunk = ch
                break
        if not chunk:
            return []

        template_suggestions = self.analyze(func_name)

        try:
            from llm_client import LLMClient

            llm = LLMClient()
            if not llm._available:
                return template_suggestions

            code = chunk.get("text", "")
            fname = chunk.get("file", "unknown")
            lang = chunk.get("language", "python")

            # Craft a focused refactoring prompt
            query = (
                f"Analyze this {lang} function '{func_name}' from {fname} "
                f"and suggest specific code improvements. "
                f"For each issue found (SQL injection, missing type hints, "
                f"bare except, missing docstring, deep nesting, too many params, "
                f"resource leak), provide a fix.\n\n"
                f"Return ONLY valid JSON, no markdown, no explanation outside JSON:\n"
                f'{{"suggestions": [{{"title": "Fix SQL injection", '
                f'"before": "old code line", "after": "fixed code line", '
                f'"explanation": "why this matters", "effort": "low"}}]}}\n\n'
                f"Code to analyze:\n```{lang}\n{code}\n```"
            )

            context = [
                {
                    "text": code,
                    "file": fname,
                    "function_name": func_name,
                    "start_line": chunk.get("start_line", 0),
                    "end_line": chunk.get("end_line", 0),
                    "language": lang,
                }
            ]

            response = llm.generate(query, context, language=lang)
            if response.startswith("[LLM KULLANILAMIYOR]"):
                return template_suggestions

            llm_suggestions = self._parse_llm_response(response, chunk, func_name)
            if llm_suggestions:
                return llm_suggestions

        except Exception as e:
            logger.warning(f"LLM refactoring failed, using template: {e}")

        return template_suggestions

    def _parse_llm_response(
        self, response: str, chunk: Dict[str, Any], func_name: str
    ) -> List[RefactorSuggestion]:
        """LLM yanitindan RefactorSuggestion listesi cikarir."""
        import json as _json
        import re as _re

        suggestions: list[RefactorSuggestion] = []

        # Try multiple JSON extraction strategies
        json_text = None

        # 1. ```json ... ``` blocks
        blocks = _re.findall(r"```json\s*(.*?)```", response, _re.DOTALL)
        if blocks:
            json_text = blocks[0].strip()

        # 2. Raw JSON object with suggestions key
        if not json_text:
            m = _re.search(
                r'\{\s*"suggestions"\s*:\s*\[.*?\]\s*\}', response, _re.DOTALL
            )
            if m:
                json_text = m.group(0)

        # 3. First balanced { ... } that parses as JSON with suggestions
        if not json_text:
            depth = 0
            start = -1
            for i, c in enumerate(response):
                if c == "{":
                    if depth == 0:
                        start = i
                    depth += 1
                elif c == "}":
                    depth -= 1
                    if depth == 0 and start >= 0:
                        candidate = response[start : i + 1]
                        try:
                            data = _json.loads(candidate)
                            if "suggestions" in data:
                                json_text = candidate
                                break
                        except _json.JSONDecodeError:
                            pass
                    start = -1

        if not json_text:
            return suggestions

        try:
            data = _json.loads(json_text)
        except _json.JSONDecodeError:
            return suggestions

        items = data.get("suggestions", [data] if isinstance(data, dict) else data)
        if not isinstance(items, list):
            items = [items]

        for item in items:
            if not isinstance(item, dict):
                continue
            suggestions.append(
                RefactorSuggestion(
                    type="llm_refactor",
                    title=item.get("title", f"Improve {func_name}"),
                    severity=item.get("severity", "warning"),
                    location=f"{chunk.get('file', '?')}:{chunk.get('start_line', 0)}",
                    function_name=func_name,
                    before=item.get("before", ""),
                    after=item.get("after", item.get("suggestion", "")) or "",
                    explanation=item.get("explanation", item.get("why", "")) or "",
                    effort=item.get("effort", "medium"),
                )
            )

        return suggestions

    def _check_extract_method(self, ch: Dict[str, Any]) -> List[RefactorSuggestion]:
        """Uzun/karmasik fonksiyonlari bol."""
        results = []
        cc = ch.get("complexity", 0)
        lines = ch.get("end_line", 0) - ch.get("start_line", 0)
        fn = ch.get("function_name", "")
        text = ch.get("text", "")

        if cc >= 15 or lines >= 200:
            # Mantiksal bloklari bul (buyuk if/for/while bloklari)
            blocks = self._find_large_blocks(text)
            if blocks:
                block = blocks[0]
                results.append(
                    RefactorSuggestion(
                        type="extract_method",
                        title=f"Extract Method: '{fn}' cok karmasik (CC={cc})",
                        severity="warning" if cc >= 15 else "info",
                        location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                        function_name=fn,
                        before=text[:300] + ("..." if len(text) > 300 else ""),
                        after=(
                            f"# Oneri: Bu blogu ayri bir metoda cikarin\n"
                            f"def _handle_{block['label']}(self, ...):\n"
                            f"    {block['preview'][:200]}\n\n"
                            f"# Ana fonksiyonda:\n"
                            f"result = self._handle_{block['label']}(...)"
                        ),
                        explanation=(
                            f"Bu fonksiyon {lines} satir ve CC={cc}. "
                            f"'{block['label']}' blogunu (~{block['lines']} satir) "
                            f"ayri bir private metoda cikarmak okunabilirligi artirir "
                            f"ve test edilebilirligi iyilestirir."
                        ),
                        effort="medium",
                    )
                )
        return results

    def _check_reduce_params(self, ch: Dict[str, Any]) -> List[RefactorSuggestion]:
        """Cok parametreli fonksiyonlari basitlestir."""
        sig = ch.get("signature", "")
        params = self._extract_params(sig)
        fn = ch.get("function_name", "")

        if len(params) > 6:
            param_list = ", ".join(params[:6]) + (
                f", ... ({len(params)} total)" if len(params) > 6 else ""
            )
            return [
                RefactorSuggestion(
                    type="reduce_params",
                    title=f"Reduce Parameters: {len(params)} parametre",
                    severity="info",
                    location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                    function_name=fn,
                    before=f"def {fn}({param_list}):",
                    after=(
                        f"@dataclass\n"
                        f"class {fn.title().replace('_', '')}Config:\n"
                        f"{chr(10).join(f'    {p}: Any' for p in params[:5])}\n\n"
                        f"def {fn}(config: {fn.title().replace('_', '')}Config):"
                    ),
                    explanation=(
                        "Parametreleri bir dataclass'ta gruplamak, "  # noqa: F541
                        "cagri yapmayi kolaylastirir ve yeni parametre "
                        "eklemeyi guvenli hale getirir."
                    ),
                    effort="low",
                )
            ]
        return []

    def _check_add_docstring(self, ch: Dict[str, Any]) -> List[RefactorSuggestion]:
        """Eksik docstring'leri tamamla."""
        doc = (ch.get("docstring") or "").strip()
        fn = ch.get("function_name", "")
        sig = ch.get("signature", "")
        _deps = ch.get("dependencies", [])[:3]  # noqa: F841

        if not doc and fn and not fn.startswith("_"):
            # Docstring taslagi olustur
            params = self._extract_params(sig)
            param_docs = "\n".join(f"        {p}: Description" for p in params[:5])
            return [
                RefactorSuggestion(
                    type="add_docstring",
                    title="Add Docstring",
                    severity="warning",
                    location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                    function_name=fn,
                    before=sig[:150],
                    after=(
                        (
                            f'"""Description of {fn}.\n\n'
                            f"Args:\n{param_docs}\n\n"
                            f"Returns:\n    Description of return value.\n"
                            f'"""'
                        )
                        if params
                        else (f'"""Description of {fn}."""')
                    ),
                    explanation="Public fonksiyonlarda docstring, kodun anlasilmasini ve IDE desteğini artirir.",
                    effort="low",
                )
            ]
        return []

    def _check_error_handling(self, ch: Dict[str, Any]) -> List[RefactorSuggestion]:
        """Hata yonetimi eksiklikleri."""
        text = ch.get("text", "")
        fn = ch.get("function_name", "")
        results = []

        # Bare except
        if re.search(r"except\s*:", text) and "except Exception" not in text:
            results.append(
                RefactorSuggestion(
                    type="add_error_handling",
                    title="Fix Bare Except",
                    severity="error",
                    location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                    function_name=fn,
                    before="except:",
                    after="except Exception as e:\n    logger.error(f'{fn} failed: {e}')\n    raise",
                    explanation="Bare 'except:' KeyboardInterrupt ve SystemExit dahil her seyi yakalar. Spesifik olun.",
                    effort="low",
                )
            )

        # File/DB open without close/with
        if re.search(r"\bopen\(", text) and "with " not in text:
            results.append(
                RefactorSuggestion(
                    type="add_error_handling",
                    title="Use 'with' statement for resource management",
                    severity="warning",
                    location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                    function_name=fn,
                    before="f = open(path)\n...",
                    after="with open(path) as f:\n    ...",
                    explanation="'with' statement ensures resources are properly closed even on exceptions.",
                    effort="low",
                )
            )

        return results

    def _check_naming(self, ch: Dict[str, Any]) -> List[RefactorSuggestion]:
        """Isimlendirme onerileri."""
        fn = ch.get("function_name", "")
        if not fn:
            return []

        # CamelCase fonksiyon → snake_case
        if re.match(r"^[a-z]+[A-Z]", fn):
            snake = re.sub(r"([A-Z])", r"_\1", fn).lower().strip("_")
            return [
                RefactorSuggestion(
                    type="rename_function",
                    title=f"Rename: {fn} → {snake}",
                    severity="info",
                    location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                    function_name=fn,
                    before=f"def {fn}(",
                    after=f"def {snake}(",
                    explanation="PEP8: fonksiyon isimleri snake_case olmalidir.",
                    effort="low",
                )
            ]
        return []

    def _check_early_return(self, ch: Dict[str, Any]) -> List[RefactorSuggestion]:
        """Deep nesting → early return."""
        text = ch.get("text", "")
        fn = ch.get("function_name", "")
        # 3+ seviye nesting tespiti
        nesting = max(
            (line.count("    ") for line in text.split("\n") if line.strip()), default=0
        )
        if nesting >= 5:  # 5+ indent seviyesi
            return [
                RefactorSuggestion(
                    type="extract_method",
                    title="Reduce Nesting with Early Return",
                    severity="info",
                    location=f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                    function_name=fn,
                    before="if condition:\n    if sub_condition:\n        if detail:\n            ...",
                    after=(
                        "if not condition:\n    return default\n"
                        "if not sub_condition:\n    return default\n"
                        "# Main logic here (flat)"
                    ),
                    explanation=(
                        f"Deep nesting ({nesting//4} levels) makes code hard to follow. "
                        "Use early returns to flatten the logic."
                    ),
                    effort="medium",
                )
            ]
        return []

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _find_large_blocks(self, text: str) -> List[Dict[str, Any]]:
        """Buyuk kod bloklarini bul (if/for/while/try)."""
        blocks = []
        lines = text.split("\n")
        current_start = 0
        current_label = ""
        current_lines = 0

        for i, line in enumerate(lines):
            stripped = line.strip()
            if re.match(r"(if |for |while |try:)", stripped):
                if current_lines > 10:
                    blocks.append(
                        {
                            "label": current_label or "block",
                            "lines": current_lines,
                            "preview": "\n".join(lines[current_start:i])[:200],
                        }
                    )
                current_start = i
                current_label = stripped.split(":")[0].split("(")[0].strip()[:20]
                current_lines = 0
            current_lines += 1

        # Son blok
        if current_lines > 10:
            blocks.append(
                {
                    "label": current_label or "block",
                    "lines": current_lines,
                    "preview": "\n".join(lines[current_start:])[:200],
                }
            )

        return sorted(blocks, key=lambda b: b["lines"], reverse=True)

    def _extract_params(self, sig: str) -> List[str]:
        """Fonksiyon imzasindan parametre isimlerini cikar."""
        if "(" not in sig:
            return []
        inner = sig.split("(", 1)[1].rsplit(")", 1)[0]
        params = []
        for p in inner.split(","):
            p = p.strip()
            if ":" in p:
                p = p.split(":", 1)[0].strip()
            if "=" in p:
                p = p.split("=", 1)[0].strip()
            if p and p != "self" and p != "cls":
                params.append(p)
        return params
