"""
Auto-Documentation Generator — Kod yapisindan otomatik dokumantasyon.
AST metadata'sini kullanarak Markdown formatinda dokuman uretir.

Cikti formatlari:
  - function_doc(name)     → Tek fonksiyon dokumani
  - file_doc(path)         → Dosya dokumani (tum fonksiyonlar)
  - module_docs(path)      → Modul/package dokumani
  - project_docs()         → Tum projenin yapisal dokumani
  - api_reference()        → Public API referansi

Kullanim:
    docgen = DocGenerator()
    docgen.load("./data/code_metadata.json")
    md = docgen.function_doc("generate")
    docgen.save_project_docs("./docs/")
"""

import json
import logging
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


class DocGenerator:
    """Otomatik dokumantasyon uretici.

    Her fonksiyon icin:
      - Imza (signature)
      - Docstring (varsa)
      - Parametreler (signature'dan cikarim)
      - Karmasiklik skoru
      - Bagimliliklar (imports + calls)
      - Cagiranlar (kimler kullaniyor)

    Dosya icin:
      - Tum fonksiyonlarin listesi
      - Sinif hiyerarsisi
      - Import haritasi
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_file: Dict[str, list[Any]] = defaultdict(list)
        self._by_class: Dict[str, list[Any]] = defaultdict(list)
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

        self._by_file.clear()
        self._by_class.clear()
        self._callers.clear()

        for ch in self._chunks:
            self._by_file[ch.get("file", "")].append(ch)
            cn = ch.get("class_name", "")
            if cn:
                self._by_class[cn].append(ch)
            for dep in ch.get("dependencies", []):
                self._callers[dep].append(ch.get("function_name", ""))

        self._loaded = True
        return True

    # ------------------------------------------------------------------
    # Generators
    # ------------------------------------------------------------------

    def function_doc(self, func_name: str) -> str:
        """Tek fonksiyon icin Markdown dokuman."""
        chunk = None
        for ch in self._chunks:
            if ch.get("function_name") == func_name:
                chunk = ch
                break
        if not chunk:
            return f"Function '{func_name}' not found."

        return self._render_function(chunk, level=2)

    def _resolve_file(self, file_path: str) -> tuple[list[Dict[str, Any]], str]:
        """Dosya yoluna gore chunk'lari bul, partial match destegi."""
        chunks = self._by_file.get(file_path, [])
        if not chunks:
            for fp in self._by_file:
                if file_path in fp:
                    return self._by_file[fp], fp
        return chunks, file_path

    def _classify_chunks(
        self, chunks: list[Dict[str, Any]]
    ) -> tuple[list[Dict[str, Any]], defaultdict[str, list[Dict[str, Any]]]]:
        """Chunk'lari sinif ve fonksiyon olarak ayir."""
        classes = defaultdict(list)
        functions = []
        for ch in chunks:
            cn = ch.get("class_name", "")
            ct = ch.get("chunk_type", "")
            if cn and ct in ("method", "class"):
                classes[cn].append(ch)
                continue
            if ch.get("function_name"):
                functions.append(ch)
        return functions, classes

    def _render_imports(self, chunks: list[Dict[str, Any]]) -> list[str]:
        """Import listesini Markdown formatinda render et."""
        all_imports = {imp for ch in chunks for imp in ch.get("imports", [])}
        if not all_imports:
            return []
        return (
            ["## Imports\n"] + [f"- `{imp}`" for imp in sorted(all_imports)[:30]] + [""]
        )

    def _render_class_section(
        self, cn: str, cls_chunks: list[Dict[str, Any]]
    ) -> list[str]:
        """Bir sinifin dokumanini render et."""
        class_def = next(
            (c for c in cls_chunks if c.get("chunk_type") == "class"), None
        )
        methods = [c for c in cls_chunks if c.get("chunk_type") == "method"]
        result = []
        if class_def:
            result.append(f"## Class: `{cn}`\n")
            doc = (class_def.get("docstring") or "").strip()
            if doc:
                result.append(f"{doc}\n")
        else:
            result.append(f"## Class: `{cn}` (methods only)\n")
        result.append(f"**Methods:** {len(methods)}\n")
        for m in methods:
            result.append(self._render_function(m, level=3))
            result.append("")
        return result

    def file_doc(self, file_path: str) -> str:
        """Bir dosyanin tum fonksiyonlari icin dokuman."""
        chunks, file_path = self._resolve_file(file_path)
        if not chunks:
            return f"File '{file_path}' not found."
        functions, classes = self._classify_chunks(chunks)
        lines = [
            f"# {Path(file_path).name}",
            f"**Path:** `{file_path}`",
            f"**Functions:** {len(functions)} | **Classes:** {len(classes)}",
            f"**Chunks:** {len(chunks)}",
            "",
            "---",
            "",
        ]
        lines += self._render_imports(chunks)
        if functions:
            lines.append("## Functions\n")
            for ch in functions:
                lines.append(self._render_function(ch, level=3))
                lines.append("")
        for cn, cls_chunks in sorted(classes.items()):
            lines += self._render_class_section(cn, cls_chunks)
        return "\n".join(lines)

    def project_docs(self, project_name: str = "Project") -> str:
        """Tum projenin yapisal dokumani (INDEX.md)."""
        lines = [
            f"# {project_name} — Code Documentation",
            f"*Auto-generated {datetime.now().strftime('%Y-%m-%d %H:%M')}*",
            "",
            "---",
            "",
            "## 📊 Overview",
            "",
        ]

        # Istatistikler
        files = len(self._by_file)
        funcs = sum(1 for ch in self._chunks if ch.get("function_name"))
        classes = len(self._by_class)
        total_lines = sum(
            ch.get("end_line", 0) - ch.get("start_line", 0) for ch in self._chunks
        )
        total_cc = sum(ch.get("complexity", 0) for ch in self._chunks)

        lines.extend(
            [
                "| Metric | Value |",
                "|--------|-------|",
                f"| Files | {files} |",
                f"| Functions | {funcs} |",
                f"| Classes | {classes} |",
                f"| Total Lines | {total_lines} |",
                f"| Avg Complexity | {round(total_cc / max(funcs, 1), 1)} |",
                "",
            ]
        )

        # File index
        lines.append("## 📁 Files\n")
        for fpath in sorted(self._by_file.keys()):
            name = Path(fpath).name
            fchunks = self._by_file[fpath]
            ffuncs = [
                c.get("function_name", "") for c in fchunks if c.get("function_name")
            ]
            lines.append(f"- [{name}]({name}.md) — {len(ffuncs)} functions")

        # API Reference
        lines.extend(
            [
                "",
                "## 🔌 API Reference",
                "",
            ]
        )

        # Public fonksiyonlar (_ ile baslamayanlar)
        public = [
            (ch.get("function_name", ""), ch)
            for ch in self._chunks
            if ch.get("function_name", "")
            and not ch.get("function_name", "").startswith("_")
        ]
        public.sort(key=lambda x: x[0])

        current_file = ""
        for fn, ch in public[:50]:
            f = ch.get("file", "")
            if f != current_file:
                current_file = f
                lines.append(f"\n### `{Path(f).stem}`\n")
            sig = (ch.get("signature") or fn)[:100]
            doc = (ch.get("docstring") or "")[:120]
            lines.append(f"#### `{fn}()`")
            lines.append(f"```python\n{sig}\n```")
            if doc:
                lines.append(f"{doc}\n")

        return "\n".join(lines)

    def save_all(self, output_dir: str = "./docs") -> Dict[str, int]:
        """Tum dokumanlari diske kaydet.

        Returns:
            {file: char_count}
        """
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        saved = {}

        # INDEX.md
        index_content = self.project_docs()
        (out / "INDEX.md").write_text(index_content, encoding="utf-8")
        saved["INDEX.md"] = len(index_content)

        # Her dosya icin
        for fpath in self._by_file:
            name = Path(fpath).stem
            doc_content = self.file_doc(fpath)
            doc_file = out / f"{name}.md"
            doc_file.write_text(doc_content, encoding="utf-8")
            saved[f"{name}.md"] = len(doc_content)

        logger.info(f"Dokumantasyon kaydedildi: {out} ({len(saved)} file)")
        return saved

    # ------------------------------------------------------------------
    # Render
    # ------------------------------------------------------------------

    def _render_function(self, ch: Dict[str, Any], level: int = 2) -> str:
        """Tek fonksiyonu Markdown olarak render et."""
        h = "#" * level
        fn = ch.get("function_name", "?")
        sig = ch.get("signature", "")
        doc = ch.get("docstring", "") or ""
        cc = ch.get("complexity", 0)
        deps = ch.get("dependencies", [])[:15]
        imports = ch.get("imports", [])[:10]
        cls = ch.get("class_name", "")
        ftype = ch.get("chunk_type", "")
        callers = [c for c in self._callers.get(fn, []) if c]

        # Baslik
        prefix = f"{cls}." if cls else ""
        lines = [
            f"{h} `{prefix}{fn}()`",
            "",
        ]

        # Metadata table
        lines.extend(
            [
                "| Property | Value |",
                "|----------|-------|",
                f"| **File** | `{ch.get('file', '?')}` |",
                f"| **Line** | {ch.get('start_line', 0)}–{ch.get('end_line', 0)} |",
                f"| **Type** | {ftype} |",
                f"| **Complexity** | {cc} {'⚠️' if cc > 7 else ''} |",
            ]
        )
        if callers:
            lines.append(
                f"| **Called by** | {', '.join(f'`{c}()`' for c in callers[:8])} |"
            )
        lines.append("")

        # Signature
        if sig:
            lines.extend(
                [
                    "**Signature:**",
                    f"```python\n{sig}\n```",
                    "",
                ]
            )

        # Docstring
        if doc.strip():
            lines.extend(
                [
                    f"{doc.strip()}",
                    "",
                ]
            )

        # Dependencies
        if deps:
            lines.append(
                "**Calls:** " + ", ".join(f"`{d}()`" for d in deps[:10]) + "\n"
            )

        # Imports
        if imports:
            lines.append(
                "**Imports:** " + ", ".join(f"`{i}`" for i in imports[:8]) + "\n"
            )

        return "\n".join(lines)
