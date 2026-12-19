"""
Cross-Reference Engine — "Bu fonksiyonu kim cagiriyor?"
AST metadata'sini kullanarak kod iliskilerini analiz eder.

Sorgular:
  - who_calls(func_name)    → Bu fonksiyonu cagiran tum fonksiyonlar
  - who_imports(module)     → Bu modulu import eden dosyalar
  - where_defined(name)     → Bu sembol nerede tanimlanmis?
  - class_hierarchy(cls)    → Sinif hiyerarsisi
  - call_graph(func_name)   → Bu fonksiyonun cagri grafi
  - find_similar(func_name) → Benzer fonksiyonlar (semantic)

Kullanim:
    xref = CrossReference()
    xref.load()  # Index'teki tum metadata'yi yukle
    results = xref.who_calls("generate")
    xref.print_callers("generate")
"""

import json
import logging
from collections import defaultdict
from typing import Any, Dict, List, Set, Tuple

logger = logging.getLogger(__name__)


class CrossReference:
    """Kod capraz-referans analiz motoru.

    Tum chunk'lardaki AST metadata'sini (imports, dependencies,
    function_name, class_name) kullanarak kod iliskilerini
    cozumler.

    Kullanim:
        xref = CrossReference()
        xref.load("./data/code_metadata.json")
        callers = xref.who_calls("generate")
        importers = xref.who_imports("openai")
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_function: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self._by_class: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self._by_file: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self._loaded = False

    # ------------------------------------------------------------------
    # Load
    # ------------------------------------------------------------------

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        """Metadata JSON dosyasini yukle ve index'le.

        Returns:
            bool: Basarili ise True.
        """
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {meta_path} — {e}")
            return False

        # Index'le
        self._by_function.clear()
        self._by_class.clear()
        self._by_file.clear()

        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if fn:
                self._by_function[fn].append(ch)
            cn = ch.get("class_name", "")
            if cn:
                self._by_class[cn].append(ch)
            fpath = ch.get("file", "")
            if fpath:
                self._by_file[fpath].append(ch)

        self._loaded = True
        logger.info(
            f"XRef yuklendi: {len(self._chunks)} chunk, "
            f"{len(self._by_function)} fonksiyon, "
            f"{len(self._by_class)} sinif, "
            f"{len(self._by_file)} dosya"
        )
        return True

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def who_calls(self, func_name: str) -> List[Dict[str, Any]]:
        """Bu fonksiyonu dogrudan cagiran tum fonksiyonlari bul.

        `dependencies` alaninda func_name gecen tum chunk'lari dondurur.

        Args:
            func_name: Aranan fonksiyon adi.

        Returns:
            Her biri {file, function_name, start_line, ...} olan liste.
        """
        if not self._loaded:
            return []
        results = []
        for ch in self._chunks:
            deps = ch.get("dependencies", [])
            if func_name in deps:
                results.append(self._summarize(ch))
        return self._deduplicate(results)

    def who_imports(self, module_name: str) -> List[Dict[str, Any]]:
        """Bu modulu import eden tum dosyalari/fonksiyonlari bul.

        Args:
            module_name: Modul adi ("openai", "numpy", "torch").

        Returns:
            Her biri {file, imports, ...} olan liste.
        """
        if not self._loaded:
            return []
        results = []
        for ch in self._chunks:
            imports = ch.get("imports", [])
            if module_name in imports or any(
                imp.startswith(module_name + ".") for imp in imports
            ):
                results.append(self._summarize(ch))
        return self._deduplicate(results)

    def where_defined(self, name: str) -> List[Dict[str, Any]]:
        """Bu fonksiyon veya sinif nerede tanimlanmis?

        Args:
            name: Fonksiyon veya sinif adi.

        Returns:
            Tanimlandigi chunk listesi.
        """
        if not self._loaded:
            return []
        results = []
        # Fonksiyon olarak ara
        for ch in self._by_function.get(name, []):
            results.append(self._summarize(ch))
        # Sinif olarak ara
        for ch in self._by_class.get(name, []):
            if ch.get("chunk_type") == "class":
                results.append(self._summarize(ch))
        return self._deduplicate(results)

    def class_hierarchy(self, class_name: str) -> Dict[str, Any]:
        """Sinifin metodlarini ve hiyerarsisini goster.

        Args:
            class_name: Sinif adi.

        Returns:
            {class_name, file, methods: [...], base_classes: [...]}
        """
        if not self._loaded:
            return {}

        class_chunks = self._by_class.get(class_name, [])
        methods = []
        base_class = ""
        file_path = ""

        for ch in class_chunks:
            if ch.get("chunk_type") == "class":
                file_path = ch.get("file", "")
                # Base class'i text'ten cikarmaya calis
                text = ch.get("text", "")
                if "(" in text:
                    import re

                    m = re.search(r"class\s+\w+\s*\(\s*(\w+)", text)
                    if m:
                        base_class = m.group(1)
            elif ch.get("chunk_type") == "method":
                methods.append(
                    {
                        "name": ch.get("function_name", ""),
                        "signature": ch.get("signature", ""),
                        "start_line": ch.get("start_line", 0),
                        "docstring": (ch.get("docstring", "") or "")[:100],
                        "complexity": ch.get("complexity", 0),
                    }
                )

        return {
            "class_name": class_name,
            "file": file_path,
            "base_class": base_class,
            "method_count": len(methods),
            "methods": methods,
        }

    def call_graph(self, func_name: str, depth: int = 2) -> Dict[str, Any]:
        """Bir fonksiyonun cagri grafini cikar (recursive, sinirli derinlik).

        Args:
            func_name: Baslangic fonksiyonu.
            depth: Maksimum derinlik.

        Returns:
            {name, file, calls: [{name, file, calls: [...]}]}
        """
        if not self._loaded or depth <= 0:
            return {"name": func_name, "calls": []}

        definitions = self.where_defined(func_name)
        if not definitions:
            return {"name": func_name, "calls": []}

        # Ilk tanimi al
        d = definitions[0]
        deps = d.get("dependencies", [])[:10]

        result = {
            "name": func_name,
            "file": d.get("file", "?"),
            "line": d.get("start_line", 0),
            "calls": [],
        }

        for dep in deps:
            if dep == func_name:
                continue
            child = self.call_graph(dep, depth - 1)
            if child:
                result["calls"].append(child)

        return result

    def find_similar(self, func_name: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Ayni bagimliliklari paylasan benzer fonksiyonlari bul.

        Jaccard similarity: paylasilan dependencies / tum dependencies.

        Args:
            func_name: Referans fonksiyon.
            top_k: Sonuc sayisi.

        Returns:
            Benzer fonksiyon listesi (Jaccard skoruyla).
        """
        if not self._loaded:
            return []

        defs = self.where_defined(func_name)
        if not defs:
            return []

        target_deps = set(defs[0].get("dependencies", []))
        if not target_deps:
            return []

        scores = []
        for fn, chunks in self._by_function.items():
            if fn == func_name:
                continue
            for ch in chunks:
                ch_deps = set(ch.get("dependencies", []))
                if not ch_deps:
                    continue
                intersection = len(target_deps & ch_deps)
                union = len(target_deps | ch_deps)
                jaccard = intersection / max(union, 1)
                if jaccard > 0.1:
                    scores.append((jaccard, self._summarize(ch)))

        scores.sort(key=lambda x: x[0], reverse=True)
        return [{**s[1], "similarity": round(s[0], 3)} for s in scores[:top_k]]

    # ------------------------------------------------------------------
    # Output
    # ------------------------------------------------------------------

    def print_callers(self, func_name: str) -> str:
        """Cagiranlari okunabilir formatta dondur."""
        callers = self.who_calls(func_name)
        if not callers:
            return f"'{func_name}' hicbir yerde cagrilmiyor."

        lines = [f"\n'{func_name}' — {len(callers)} cagiran:"]
        for i, c in enumerate(callers, 1):
            loc = f"{c['file']}:{c['start_line']}"
            fn = c.get("function_name", "(top-level)")
            lines.append(f"  [{i}] {loc} → {fn}()")
            if c.get("signature"):
                lines.append(f"      {c['signature'][:100]}")
        return "\n".join(lines)

    def print_importers(self, module_name: str) -> str:
        """Import edenleri okunabilir formatta dondur."""
        importers = self.who_imports(module_name)
        if not importers:
            return f"'{module_name}' hicbir yerde import edilmiyor."

        by_file: Dict[str, list[Any]] = defaultdict(list)
        for imp in importers:
            by_file[imp["file"]].append(imp)

        lines = [
            f"\n'{module_name}' — {len(importers)} referans, {len(by_file)} dosya:"
        ]
        for fpath, refs in by_file.items():
            fns = [r.get("function_name", "(top)") for r in refs]
            lines.append(f"  {fpath}: {', '.join(fns[:5])}")
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _summarize(self, ch: Dict[str, Any]) -> Dict[str, Any]:
        """Bir chunk'in ozetini cikar."""
        return {
            "file": ch.get("file", "?"),
            "start_line": ch.get("start_line", 0),
            "end_line": ch.get("end_line", 0),
            "function_name": ch.get("function_name", ""),
            "class_name": ch.get("class_name", ""),
            "signature": ch.get("signature", ""),
            "docstring": (ch.get("docstring", "") or "")[:150],
            "dependencies": ch.get("dependencies", []),
            "imports": ch.get("imports", []),
            "complexity": ch.get("complexity", 0),
            "chunk_type": ch.get("chunk_type", ""),
            "language": ch.get("language", ""),
        }

    def _deduplicate(self, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Ayni fonksiyon + dosya'ya gore tekrarlari temizle."""
        seen: Set[Tuple[str, int]] = set()
        unique = []
        for r in results:
            key = (r["file"], r["start_line"])
            if key not in seen:
                seen.add(key)
                unique.append(r)
        return unique

    @property
    def stats(self) -> Dict[str, Any]:
        return {
            "total_chunks": len(self._chunks),
            "functions": len(self._by_function),
            "classes": len(self._by_class),
            "files": len(self._by_file),
            "loaded": self._loaded,
        }
