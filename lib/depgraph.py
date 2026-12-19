"""
Dependency Graph Engine — Rich Tree + networkx ile bagimlilik analizi.
Import zincirleri, cagri zincirleri, sinif hiyerarsileri.

Kullanim:
    dg = DepGraph()
    dg.load("./data/code_metadata.json")
    dg.import_tree("openai")        # Kim openai'i import ediyor?
    dg.call_chain("generate", 3)    # generate → ask → main zinciri
    dg.most_imported(10)            # En cok import edilen moduller
"""

import json
import logging
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set

logger = logging.getLogger(__name__)


class DepGraph:
    """Bagimlilik grafi analiz motoru.

    Tum chunk'lardaki imports ve dependencies verisini kullanarak
    import agaci, cagri zinciri, baglanti analizi yapar.

    Rich Tree ile ASCII gorunumu:
      openai
      ├── llm_client.py
      │   ├── _init_client()
      │   └── generate()
      └── config.py
          └── LLMConfig()
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        # module → [chunk, ...] (kim hangi modulu import ediyor)
        self._importers: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        # func_name → [chunk, ...] (kim hangi fonksiyonu cagiriyor)
        self._callers: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        # file → [chunk, ...]
        self._by_file: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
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

        self._importers.clear()
        self._callers.clear()
        self._by_file.clear()

        for ch in self._chunks:
            fpath = ch.get("file", "")
            if fpath:
                self._by_file[fpath].append(ch)

            for imp in ch.get("imports", []):
                # Top-level module adi (openai, torch, numpy, ...)
                top = imp.split(".")[0]
                self._importers[top].append(ch)

            for dep in ch.get("dependencies", []):
                self._callers[dep].append(ch)

        self._loaded = True
        logger.info(
            f"DepGraph: {len(self._chunks)} chunk, "
            f"{len(self._importers)} imported modules, "
            f"{len(self._callers)} called functions"
        )
        return True

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def import_tree(self, module_name: str, max_depth: int = 3) -> Dict[str, Any]:
        """Bu modulu import edenleri agac olarak goster.

        Returns:
            {module, files: [{file, functions: [...]}]}
        """
        if not self._loaded:
            return {}

        importers = self._importers.get(module_name, [])
        by_file: Dict[str, List[str]] = defaultdict(list)
        for ch in importers:
            fn = ch.get("function_name", "")
            cls = ch.get("class_name", "")
            label = f"{cls}.{fn}()" if cls and fn else (fn or cls or "(top-level)")
            by_file[ch.get("file", "?")].append(label)

        return {
            "module": module_name,
            "total_references": len(importers),
            "file_count": len(by_file),
            "files": [
                {"file": f, "functions": sorted(set(funcs))}
                for f, funcs in sorted(by_file.items())
            ],
        }

    def call_chain(self, func_name: str, max_depth: int = 3) -> Dict[str, Any]:
        """Bir fonksiyonu cagiranlarin zincirini cikar.

        Returns:
            Recursive {name, callers: [{name, file, callers: [...]}]}
        """
        if not self._loaded or max_depth <= 0:
            return {"name": func_name, "callers": []}

        callers = self._callers.get(func_name, [])[:8]
        chain = {"name": func_name, "callers": []}
        seen = {func_name}

        for ch in callers:
            cn = ch.get("function_name", "")
            if not cn or cn in seen:
                continue
            seen.add(cn)
            child = self.call_chain(cn, max_depth - 1)
            if child:
                child["file"] = ch.get("file", "?")
                child["line"] = ch.get("start_line", 0)
                chain["callers"].append(child)  # type: ignore[attr-defined]

        return chain

    def most_imported(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """En cok import edilen moduller."""
        ranked = sorted(self._importers.items(), key=lambda x: len(x[1]), reverse=True)
        return [
            {
                "module": mod,
                "count": len(chunks),
                "files": len(set(c.get("file", "") for c in chunks)),
            }
            for mod, chunks in ranked[:top_n]
        ]

    def most_called(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """En cok cagrilan fonksiyonlar."""
        ranked = sorted(self._callers.items(), key=lambda x: len(x[1]), reverse=True)
        return [
            {
                "function": fn,
                "count": len(chunks),
                "files": len(set(c.get("file", "") for c in chunks)),
            }
            for fn, chunks in ranked[:top_n]
        ]

    def file_coupling(self, file_path: str) -> Dict[str, Any]:
        """Bir dosyanin diger dosyalarla baglanti yogunlugu.

        Returns:
            {file, imports_from: [...], imported_by: [...], internal_calls: int}
        """
        if not self._loaded:
            return {}

        my_chunks = self._by_file.get(file_path, [])
        if not my_chunks:
            return {"file": file_path, "imports_from": [], "imported_by": []}

        # Bu dosyanin import ettigi moduller
        my_imports: Set[str] = set()
        for ch in my_chunks:
            for imp in ch.get("imports", []):
                my_imports.add(imp.split(".")[0])

        # Hangi dosyalar bu dosyayi kullaniyor?
        my_file_name = Path(file_path).stem
        used_by: Set[str] = set()
        for ch in self._chunks:
            if ch.get("file") == file_path:
                continue
            for imp in ch.get("imports", []):
                if my_file_name in imp:
                    used_by.add(ch.get("file", ""))
                    break

        # Ic cagrilar (kendi fonksiyonlari arasinda)
        my_funcs = {
            ch.get("function_name", "") for ch in my_chunks if ch.get("function_name")
        }
        internal = sum(
            1
            for ch in my_chunks
            for dep in ch.get("dependencies", [])
            if dep in my_funcs
        )

        return {
            "file": file_path,
            "chunk_count": len(my_chunks),
            "function_count": len(my_funcs),
            "imports_from": sorted(my_imports),
            "imported_by": sorted(used_by)[:10],
            "internal_calls": internal,
        }

    # ------------------------------------------------------------------
    # Rich Tree Formatting
    # ------------------------------------------------------------------

    def format_import_tree(self, module_name: str) -> str:
        """Import agacini Rich Tree formatinda dondur."""
        tree = self.import_tree(module_name)
        if not tree or tree["total_references"] == 0:
            return f"'{module_name}' hicbir yerde import edilmiyor."

        lines = [
            f"[bold cyan]{module_name}[/bold cyan] ({tree['total_references']} ref, {tree['file_count']} file)"
        ]
        for i, f in enumerate(tree["files"]):
            is_last = i == len(tree["files"]) - 1
            prefix = "└── " if is_last else "├── "
            lines.append(f"{prefix}[yellow]{f['file']}[/yellow]")
            cprefix = "    " if is_last else "│   "
            for j, fn in enumerate(f["functions"]):
                c2 = "└── " if j == len(f["functions"]) - 1 else "├── "
                lines.append(f"{cprefix}{c2}[dim]{fn}[/dim]")
        return "\n".join(lines)

    def format_call_chain(self, func_name: str, max_depth: int = 3) -> str:
        """Cagri zincirini Rich Tree formatinda dondur."""
        chain = self.call_chain(func_name, max_depth)
        return self._format_chain_node(chain, "")

    def _format_chain_node(self, node: Dict[str, Any], prefix: str) -> str:
        name = node.get("name", "?")
        f = node.get("file", "")
        item = node.get("line", 0)
        loc = f"{f}:{item}" if f else ""
        result = f"{prefix}[bold]{name}[/bold] [dim]{loc}[/dim]\n"
        callers = node.get("callers", [])
        for i, c in enumerate(callers):
            is_last = i == len(callers) - 1
            new_prefix = prefix.replace("├── ", "│   ").replace("└── ", "    ")
            result += f"{new_prefix}{'└── ' if is_last else '├── '}"
            result += self._format_chain_node(
                c, new_prefix + ("    " if is_last else "│   ")
            )
        return result

    def format_ranking(self, items: List[Dict[str, Any]], label_key: str) -> str:
        """Siralama listesini formatla."""
        lines = []
        max_count = items[0]["count"] if items else 1
        for i, item in enumerate(items[:15], 1):
            name = item.get(label_key, "?")
            count = item.get("count", 0)
            files = item.get("files", 0)
            bar_len = int(count / max(max_count, 1) * 20)
            bar = "█" * bar_len + "░" * (20 - bar_len)
            lines.append(
                f"  [{i:2d}] {bar} [cyan]{name}[/cyan] ({count}, {files} file)"
            )
        return "\n".join(lines)

    @property
    def stats(self) -> Dict[str, Any]:
        return {
            "total_chunks": len(self._chunks),
            "unique_modules": len(self._importers),
            "unique_calls": len(self._callers),
            "files": len(self._by_file),
        }
