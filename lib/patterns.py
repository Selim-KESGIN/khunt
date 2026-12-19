"""
Design Pattern Detector — Kod yapisindan tasarim desenlerini tespit eder.

Tespit edilen desenler:
  - Singleton: __init__ kontrolu + class-level instance
  - Factory: "create" prefix + farkli tipler donduren metod
  - Strategy: abstract base + multiple concrete implementations
  - Observer: subscribe/notify/unsubscribe pattern
  - Decorator: wraps another function, adds behavior
  - Builder: chainable methods returning self
  - Adapter: wraps external API, translates interface

Anti-pattern tespiti:
  - God Class: 30+ metod, 1000+ satir
  - Spaghetti: CC > 25, 300+ satir, 10+ bagimli
  - Shotgun Surgery: bir degisiklik cok dosyayi etkiliyor

Kullanim:
    pd = PatternDetector()
    pd.load("./data/code_metadata.json")
    patterns = pd.detect()
    for p in patterns:
        print(f"{p['pattern']}: {p['location']}")
"""

import json
import logging
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set

logger = logging.getLogger(__name__)


class PatternDetector:
    """Tasarim deseni ve anti-desen tespit motoru.

    Kod metadata'sini (function_name, class_name, text, complexity,
    dependencies) analiz ederek yaygin tasarim desenlerini ve
    problemli kod yapilarini tespit eder.
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_class: Dict[str, list[Any]] = defaultdict(list)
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

        self._by_class.clear()
        for ch in self._chunks:
            cn = ch.get("class_name", "")
            if cn:
                self._by_class[cn].append(ch)

        self._loaded = True
        logger.info(
            f"PatternDetector: {len(self._chunks)} chunks, "
            f"{len(self._by_class)} classes"
        )
        return True

    # ------------------------------------------------------------------
    # Design Patterns
    # ------------------------------------------------------------------

    def detect(self) -> List[Dict[str, Any]]:
        """Tum desenleri tespit et."""
        if not self._loaded:
            return []
        results = []
        results.extend(self._detect_singleton())
        results.extend(self._detect_factory())
        results.extend(self._detect_strategy())
        results.extend(self._detect_decorator())
        results.extend(self._detect_builder())
        results.extend(self._detect_observer())
        results.extend(self._detect_antipatterns())
        return results

    def _detect_singleton(self) -> List[Dict[str, Any]]:
        """Singleton: sinif seviyesinde _instance + __new__ veya module-level instance."""
        results = []
        for ch in self._chunks:
            if ch.get("chunk_type") != "class":
                continue
            text = ch.get("text", "")
            cls = ch.get("class_name", "")
            # Singleton pattern gostergeleri
            indicators = 0
            if re.search(r"_instance\s*=\s*None", text):
                indicators += 1
            if re.search(r"def __new__\(cls", text):
                indicators += 1
            if re.search(r"cls\._instance", text):
                indicators += 1
            if re.search(r"@staticmethod\s*\n\s*def get_instance", text) or re.search(
                r"@classmethod\s*\n\s*def get_instance", text
            ):
                indicators += 1
            if indicators >= 2:
                results.append(
                    {
                        "pattern": "Singleton",
                        "confidence": "high" if indicators >= 3 else "medium",
                        "location": f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                        "class": cls,
                        "evidence": f"Instance control pattern detected ({indicators} indicators)",
                    }
                )
        return results

    def _detect_factory(self) -> List[Dict[str, Any]]:
        """Factory: 'create'/'build'/'make' prefix + farkli tipler donduren."""
        results = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn or not any(
                fn.startswith(p) for p in ("create", "build", "make", "factory")
            ):
                continue
            text = ch.get("text", "")
            # Birden fazla class/sinif referansi var mi?
            class_refs = set(re.findall(r"\b([A-Z][a-zA-Z]+)\(", text))
            if len(class_refs) >= 2:
                results.append(
                    {
                        "pattern": "Factory",
                        "confidence": "high" if len(class_refs) >= 3 else "medium",
                        "location": f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                        "function": fn,
                        "evidence": f"Creates multiple types: {', '.join(sorted(class_refs)[:5])}",
                    }
                )
        return results

    def _detect_strategy(self) -> List[Dict[str, Any]]:
        """Strategy: abstract base class + multiple concrete implementations."""
        results = []
        for cn, chunks in self._by_class.items():
            # Abstract-like: __init__ olmayan veya abstract metod iceren
            methods = [
                c.get("function_name", "")
                for c in chunks
                if c.get("chunk_type") == "method"
            ]
            if len(methods) < 2:
                continue

            # Ayni metodu implemente eden baska siniflar var mi?
            for method in methods:
                if method in ("__init__", "__repr__", "__str__", "__del__"):
                    continue  # skip dunder methods, they're not strategy indicators
                implementors = []
                for other_cn, other_chunks in self._by_class.items():
                    if other_cn == cn:
                        continue
                    other_methods = [c.get("function_name", "") for c in other_chunks]
                    if method in other_methods:
                        implementors.append(other_cn)
                if len(implementors) >= 2:
                    results.append(
                        {
                            "pattern": "Strategy",
                            "confidence": "medium",
                            "location": f"via {cn}.{method}()",
                            "class": cn,
                            "evidence": f"Method '{method}' implemented by: {', '.join(implementors[:5])}",
                        }
                    )
                    break  # bir metod yeterli
        return results[:10]

    def _detect_decorator(self) -> List[Dict[str, Any]]:
        """Decorator: bir fonksiyonu saran ve davranis ekleyen."""
        results = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn:
                continue
            text = ch.get("text", "")
            # Ic ice fonksiyon (wrapper pattern)
            inner_funcs = re.findall(r"def\s+(wrapper|inner|_wrapped|decorated)", text)
            if inner_funcs:
                # Disariya inner fonksiyonu donduruyor mu?
                if re.search(r"return\s+(wrapper|inner|_wrapped)", text):
                    results.append(
                        {
                            "pattern": "Decorator",
                            "confidence": "high",
                            "location": f"{ch.get('file', '?')}:{ch.get('start_line', 0)}",
                            "function": fn,
                            "evidence": f"Wrapper function detected: {inner_funcs[0]}()",
                        }
                    )
        return results

    def _detect_builder(self) -> List[Dict[str, Any]]:
        """Builder: zincirleme metodlar (return self)."""
        results = []
        for cn, chunks in self._by_class.items():
            chainable = 0
            for ch in chunks:
                if ch.get("chunk_type") != "method":
                    continue
                text = ch.get("text", "")
                if re.search(r"return\s+self\s*$", text, re.MULTILINE):
                    chainable += 1
            if chainable >= 3:
                # build/finalize metodu var mi?
                method_names = [c.get("function_name", "") for c in chunks]
                has_build = any(
                    "build" in m or "create" in m or m == "done" for m in method_names
                )
                results.append(
                    {
                        "pattern": "Builder",
                        "confidence": "high" if has_build else "medium",
                        "location": f"class {cn}",
                        "class": cn,
                        "evidence": f"{chainable} chainable methods"
                        + (" + build method" if has_build else ""),
                    }
                )
        return results

    def _detect_observer(self) -> List[Dict[str, Any]]:
        """Observer: subscribe/notify/unsubscribe/emit/listen pattern."""
        results = []
        observer_keywords = {
            "subscribe",
            "unsubscribe",
            "notify",
            "emit",
            "add_listener",
            "remove_listener",
            "fire",
            "dispatch",
        }
        for cn, chunks in self._by_class.items():
            method_names = {c.get("function_name", "") for c in chunks}
            matches = observer_keywords & method_names
            if len(matches) >= 2:
                results.append(
                    {
                        "pattern": "Observer",
                        "confidence": "high" if len(matches) >= 3 else "medium",
                        "location": f"class {cn}",
                        "class": cn,
                        "evidence": f"Observer methods: {', '.join(sorted(matches))}",
                    }
                )
        return results

    # ------------------------------------------------------------------
    # Anti-Patterns
    # ------------------------------------------------------------------

    def _detect_antipatterns(self) -> List[Dict[str, Any]]:
        """Kod anti-desenlerini tespit et. Test dosyalari haric."""
        results = []
        results.extend(self._detect_god_class())
        results.extend(self._detect_spaghetti())
        results.extend(self._detect_shotgun_surgery())
        return results

    def _is_test_file(self, fpath: str) -> bool:
        """Test dosyasi mi? (test_*.py veya */test/* pattern)"""
        name = Path(fpath).name
        return name.startswith("test_") or "/test" in fpath or "\\test" in fpath

    def _detect_god_class(self) -> List[Dict[str, Any]]:
        """God Class: cok fazla metod/satir/sorumluluk.
        Gercek God Class esigi: 30+ metod VE 1000+ satir."""
        results = []
        for cn, chunks in self._by_class.items():
            if chunks and self._is_test_file(chunks[0].get("file", "")):
                continue
            methods = [c for c in chunks if c.get("chunk_type") == "method"]
            total_lines = sum(
                c.get("end_line", 0) - c.get("start_line", 0) for c in chunks
            )
            if len(methods) >= 30 and total_lines >= 1000:
                results.append(
                    {
                        "pattern": "⚠️ God Class",
                        "confidence": "high",
                        "location": f"class {cn} ({len(methods)} methods, {total_lines} lines)",
                        "class": cn,
                        "evidence": f"{len(methods)} methods, {total_lines} lines — split by responsibility.",
                        "severity": "warning",
                    }
                )
        return results

    def _detect_spaghetti(self) -> List[Dict[str, Any]]:
        """Spaghetti Code: yuksek CC + uzun + cok bagimli.
        Gercek esik: CC > 25 VE 300+ satir VE 10+ bagimlilik."""
        results = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn:
                continue
            if self._is_test_file(ch.get("file", "")):
                continue
            cc = ch.get("complexity", 0)
            lines = ch.get("end_line", 0) - ch.get("start_line", 0)
            deps = len(ch.get("dependencies", []))
            if cc >= 25 and lines >= 300 and deps >= 10:
                results.append(
                    {
                        "pattern": "🔴 Spaghetti Code",
                        "confidence": "high",
                        "location": f"{fn}() @ {ch.get('file', '?')}:{ch.get('start_line', 0)}",
                        "function": fn,
                        "evidence": f"CC={cc}, {lines} lines, {deps} dependencies. Needs decomposition.",
                        "severity": "error",
                    }
                )
        return results

    def _detect_shotgun_surgery(self) -> List[Dict[str, Any]]:
        """Shotgun Surgery: bir degisikligin cok dosyayi etkilemesi."""
        callers_by_file: Dict[str, Set[str]] = defaultdict(set)
        func_names: Dict[str, dict[str, Any]] = {}
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if fn:
                func_names[fn] = ch
        for ch in self._chunks:
            for dep in ch.get("dependencies", []):
                callers_by_file[dep].add(ch.get("file", ""))
        results = []
        for fn, files in callers_by_file.items():
            if len(files) >= 5 and fn in func_names:
                if self._is_test_file(func_names[fn].get("file", "")):
                    continue
                results.append(
                    {
                        "pattern": "🟡 Shotgun Surgery Risk",
                        "confidence": "medium",
                        "location": f"{fn}() @ {func_names[fn].get('file', '?')}",
                        "function": fn,
                        "evidence": f"Called from {len(files)} different files. Changes affect many places.",
                        "severity": "warning",
                    }
                )
        results.sort(
            key=lambda x: len(callers_by_file.get(x["function"], set())), reverse=True
        )
        return results[:8]
