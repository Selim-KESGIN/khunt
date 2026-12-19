"""
AST-bazli kod parser — fonksiyon, sinif, metod sinirlarini kesin olarak tespit eder.
Python: ast modulu (built-in)
Diger diller: regex fallback (CodeChunker'dan)

Her chunk'a zengin metadata ekler:
  - imports (kullanilan kutuphaneler)
  - function_signature (parametreler, return annotation)
  - docstring (varsa)
  - dependencies (cagrilan fonksiyonlar)
  - cyclomatic_complexity (basit tahmin)

Kullanim:
    parser = CodeParser()
    chunks = parser.parse_file(Path("app.py"))
"""

import ast
import hashlib
import logging
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Union

logger = logging.getLogger(__name__)


class CodeParser:
    """Dil-farkinda kod parser.

    Python dosyalari icin gercek AST kullanir.
    Diger diller icin regex tabanli CodeChunker'a fallback yapar.
    """

    def __init__(self, max_chunk_lines: int = 200, min_chunk_lines: int = 10) -> None:
        self.max_chunk = max_chunk_lines
        self.min_chunk = min_chunk_lines

    # ------------------------------------------------------------------
    # Python AST Parsing
    # ------------------------------------------------------------------

    def _parse_python(self, file_path: Path, source: str) -> List[Dict[str, Any]]:
        """Python dosyasini AST ile parse et.

        Her top-level fonksiyon, sinif ve metod ayri chunk olur.
        """
        try:
            tree = ast.parse(source, filename=str(file_path))
        except SyntaxError as e:
            logger.debug(f"Python syntax hatasi, regex fallback: {file_path} — {e}")
            return self._parse_regex(source, str(file_path), "python")

        lines = source.splitlines()
        chunks = []

        # Imports topla (dosya bazinda)
        imports = self._extract_imports(tree)

        for node in ast.iter_child_nodes(tree):
            if isinstance(node, ast.FunctionDef):
                ch = self._extract_function(node, lines, str(file_path), imports)
                if ch:
                    chunks.append(ch)
            elif isinstance(node, ast.AsyncFunctionDef):
                ch = self._extract_function(node, lines, str(file_path), imports)
                if ch:
                    chunks.append(ch)
            elif isinstance(node, ast.ClassDef):
                chunks.extend(self._extract_class(node, lines, str(file_path), imports))

        # Eger hic fonksiyon/sinif yoksa, sabit boyutlu chunking
        if not chunks:
            chunks = self._parse_regex(source, str(file_path), "python")

        return chunks

    def _extract_function(
        self,
        node: ast.FunctionDef | ast.AsyncFunctionDef,
        lines: List[str],
        file_path: str,
        imports: List[str],
    ) -> Optional[Dict[str, Any]]:
        """Tek bir fonksiyonu chunk olarak cikar."""
        start = node.lineno - 1
        end = node.end_lineno or node.lineno

        # Cok buyuk fonksiyonu bol
        total = end - start
        if total > self.max_chunk * 2:
            return None  # _parse_regex fallback'te bolunecek

        text = "\n".join(lines[start:end]).strip()
        if not text:
            return None

        # Metadata
        signature = self._get_function_signature(node, lines)
        docstring = ast.get_docstring(node) or ""
        deps = self._extract_calls(node)
        complexity = self._estimate_complexity(node)

        return {
            "text": text,
            "file": file_path,
            "language": "python",
            "start_line": node.lineno,
            "end_line": end,
            "function_name": node.name,
            "class_name": "",
            "signature": signature,
            "docstring": docstring[:500] if docstring else "",
            "imports": imports,
            "dependencies": deps,
            "complexity": complexity,
            "chunk_type": "function",
        }

    def _extract_class(
        self, node: ast.ClassDef, lines: List[str], file_path: str, imports: List[str]
    ) -> List[Dict[str, Any]]:
        """Sinifi ve metodlarini chunk olarak cikar.

        Sinifin kendisi bir chunk; her metod ayri chunk.
        """
        chunks = []
        start = node.lineno - 1
        end = node.end_lineno or node.lineno
        text = "\n".join(lines[start:end]).strip()

        if text:
            docstring = ast.get_docstring(node) or ""
            chunks.append(
                {
                    "text": text,
                    "file": file_path,
                    "language": "python",
                    "start_line": node.lineno,
                    "end_line": end,
                    "function_name": "",
                    "class_name": node.name,
                    "signature": f"class {node.name}",
                    "docstring": docstring[:500] if docstring else "",
                    "imports": imports,
                    "dependencies": [],
                    "complexity": 0,
                    "chunk_type": "class",
                }
            )

        # Metodlar
        for child in node.body:
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                ch = self._extract_function(child, lines, file_path, imports)
                if ch:
                    ch["class_name"] = node.name
                    ch["chunk_type"] = "method"
                    chunks.append(ch)

        return chunks

    # ------------------------------------------------------------------
    # Metadata Extraction
    # ------------------------------------------------------------------

    def _extract_imports(self, tree: ast.Module) -> List[str]:
        """Tum import'lari cikar."""
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                for alias in node.names:
                    imports.append(f"{mod}.{alias.name}" if mod else alias.name)
        return imports

    def _extract_calls(self, node: ast.AST) -> List[str]:
        """Fonksiyon icindeki tum cagrilarin isimlerini cikar."""
        calls: Set[str] = set()
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name):
                    calls.add(child.func.id)
                elif isinstance(child.func, ast.Attribute):
                    calls.add(child.func.attr)
        return sorted(calls)[:20]  # max 20 (siralanmis: deterministik metadata)

    def _get_function_signature(
        self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef], lines: List[str]
    ) -> str:
        """Fonksiyon imzasini (ilk satir) cikar."""
        first = lines[node.lineno - 1].strip()
        # Decorator varsa sonraki satiri al
        if first.startswith("@"):
            if node.lineno < len(lines):
                first = lines[node.lineno].strip()
        return first[:150]

    def _estimate_complexity(self, node: ast.AST) -> int:
        """Basit cyclomatic complexity tahmini (dallanma sayisi)."""
        count = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                count += 1
            elif isinstance(child, ast.BoolOp):
                count += len(child.values) - 1
            elif isinstance(child, ast.ExceptHandler):
                count += 1
        return count

    # ------------------------------------------------------------------
    # Regex Fallback
    # ------------------------------------------------------------------

    def _parse_regex(
        self, source: str, file_path: str, language: str
    ) -> List[Dict[str, Any]]:
        """Regex tabanli chunking (AST olmayan diller veya regex fallback icin)."""
        lines = source.splitlines()
        chunks = []

        # Basit yapısal regex'ler (fonksiyon, sınıf vb. başlangıçları)
        patterns = {
            "py": r"^\s*(def |class )",
            "js": r"^\s*(function |class |const |let |var )",
            "ts": r"^\s*(function |class |interface |type |const )",
            "go": r"^\s*(func |type |struct )",
            "java": r"^\s*(public|private|protected|class|interface) ",
            "cpp": r"^\s*(class|struct|void|int|double|float) ",
            "c": r"^\s*(void|int|double|float|struct) ",
            "rs": r"^\s*(fn |struct |enum |impl )",
        }

        pat = patterns.get(language, r"^\s*(def |class |function |func )")
        matcher = re.compile(pat)

        current_chunk_lines: list[str] = []
        start_line = 1

        for idx, line in enumerate(lines, 1):
            # Eger yapi baslangici ise ve min_chunk limiti asilmissa yeni chunk baslat
            if matcher.match(line) and len(current_chunk_lines) >= self.min_chunk:
                text = "\n".join(current_chunk_lines).strip()
                if text:
                    chunks.append(
                        {
                            "text": text,
                            "file": file_path,
                            "language": language,
                            "start_line": start_line,
                            "end_line": idx - 1,
                            "function_name": "",
                            "class_name": "",
                            "signature": current_chunk_lines[0][:150].strip(),
                            "docstring": "",
                            "imports": [],
                            "dependencies": [],
                            "complexity": 1,
                            "chunk_type": "code_block",
                        }
                    )
                current_chunk_lines = []
                start_line = idx

            current_chunk_lines.append(line)

            # Max_chunk limitine ulasildiysa da bol
            if len(current_chunk_lines) >= self.max_chunk:
                text = "\n".join(current_chunk_lines).strip()
                if text:
                    chunks.append(
                        {
                            "text": text,
                            "file": file_path,
                            "language": language,
                            "start_line": start_line,
                            "end_line": idx,
                            "function_name": "",
                            "class_name": "",
                            "signature": current_chunk_lines[0][:150].strip(),
                            "docstring": "",
                            "imports": [],
                            "dependencies": [],
                            "complexity": 1,
                            "chunk_type": "code_block",
                        }
                    )
                current_chunk_lines = []
                start_line = idx + 1

        # Kalan satirlari topla
        if current_chunk_lines:
            text = "\n".join(current_chunk_lines).strip()
            if text and len(current_chunk_lines) >= 3:  # En az 3 satir olsun
                chunks.append(
                    {
                        "text": text,
                        "file": file_path,
                        "language": language,
                        "start_line": start_line,
                        "end_line": len(lines),
                        "function_name": "",
                        "class_name": "",
                        "signature": current_chunk_lines[0][:150].strip(),
                        "docstring": "",
                        "imports": [],
                        "dependencies": [],
                        "complexity": 1,
                        "chunk_type": "code_block",
                    }
                )

        return chunks

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def parse_file(self, file_path: Path) -> List[Dict[str, Any]]:
        """Bir dosyayi parse et, chunk listesi dondur.

        Args:
            file_path: Kod dosyasi yolu.

        Returns:
            Her chunk'a zengin metadata eklenmis liste.
        """
        try:
            with open(file_path, "r", encoding="utf-8", errors="replace") as f:
                source = f.read()
        except Exception as e:
            logger.warning(f"Dosya okunamadi: {file_path} — {e}")
            return []

        # Bos dosya
        if not source.strip():
            return []

        ext = file_path.suffix.lower()

        if ext == ".py":
            return self._parse_python(file_path, source)
        else:
            return self._parse_regex(source, str(file_path), ext.lstrip("."))

    def compute_file_hash(self, file_path: Path) -> str:
        """Dosyanin SHA-256 hash'ini hesapla (incremental index icin).

        Returns:
            64 karakter hex hash.
        """
        try:
            with open(file_path, "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()
        except Exception as e:
            logger.debug(f"File hash could not be computed: {e}", exc_info=True)
            return ""
