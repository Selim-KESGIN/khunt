"""
Code-RAG Pro — Code Metadata JSON Schema (Pydantic).

Defines the structure of code_metadata.json with Pydantic models.
Provides validation, serialization and IDE support.

Usage:
    from metadata_schema import CodeChunk, validate_metadata

    chunk = CodeChunk(**raw_dict)  # Validates automatically
    chunks = validate_metadata(json_path)  # Validates entire file

Author: Selim Keskin
"""

from typing import Any, Dict, List

try:
    from pydantic import BaseModel, Field
except ImportError:
    raise ImportError("Pydantic is not installed: pip install pydantic")


class CodeChunk(BaseModel):
    """Metadata of a single code piece."""

    file: str = Field(..., description="File path")
    function_name: str = Field(default="", description="Function name")
    class_name: str = Field(default="", description="Class name")
    chunk_type: str = Field(default="function", description="chunk type: function, class, method, module")
    start_line: int = Field(..., ge=1, description="Start line")
    end_line: int = Field(..., ge=1, description="End line")
    text: str = Field(default="", description="Code text")
    docstring: str = Field(default="", description="Docstring")
    signature: str = Field(default="", description="Function signature")
    complexity: int = Field(default=0, ge=0, description="Cyclomatic complexity")
    language: str = Field(default="python", description="Programlama dili")
    dependencies: List[str] = Field(default_factory=list, description="Dependencies")
    imports: List[str] = Field(default_factory=list, description="Import'lar")
    callers: List[str] = Field(default_factory=list, description="Calling functions")
    extras: Dict[str, Any] = Field(default_factory=dict, description="Ek alanlar")

    @property
    def line_count(self) -> int:
        """Line count of the function."""
        return max(0, self.end_line - self.start_line)

    @property
    def is_empty(self) -> bool:
        """Is the code text empty?"""
        return not self.text.strip()


class MetadataContainer(BaseModel):
    """Container holding all metadata chunks."""

    chunks: List[CodeChunk] = Field(default_factory=list)
    total_files: int = Field(default=0)
    total_functions: int = Field(default=0)
    total_classes: int = Field(default=0)

    def by_file(self) -> Dict[str, List[CodeChunk]]:
        """Group chunks by file name."""
        result: Dict[str, List[CodeChunk]] = {}
        for ch in self.chunks:
            result.setdefault(ch.file, []).append(ch)
        return result

    def by_function(self) -> Dict[str, List[CodeChunk]]:
        """Group chunks by function name."""
        result: Dict[str, List[CodeChunk]] = {}
        for ch in self.chunks:
            if ch.function_name:
                result.setdefault(ch.function_name, []).append(ch)
        return result


def validate_metadata(path: str = "./data/code_metadata.json") -> List[CodeChunk]:
    """Read and validate code_metadata.json.

    Args:
        path: path of the metadata file.

    Returns:
        List of validated CodeChunks.

    Raises:
        FileNotFoundError: Dosya bulunamazsa.
        pydantic.ValidationError: Veri validasyonunda error olursa.
    """
    import json

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return [CodeChunk(**item) for item in data]
    elif isinstance(data, dict):
        container = MetadataContainer(**data)
        return container.chunks
    else:
        raise ValueError(f"Beklenmeyen metadata formati: {type(data)}")
