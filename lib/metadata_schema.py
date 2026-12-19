"""
Code-RAG Pro — Code Metadata JSON Schema (Pydantic).

code_metadata.json dosyasının yapısını Pydantic modelleri ile tanımlar.
Validation, serialization ve IDE desteği sağlar.

Kullanım:
    from metadata_schema import CodeChunk, validate_metadata

    chunk = CodeChunk(**raw_dict)  # Validates automatically
    chunks = validate_metadata(json_path)  # Validates entire file
"""

from typing import Any, Dict, List

try:
    from pydantic import BaseModel, Field
except ImportError:
    raise ImportError("Pydantic kurulu degil: pip install pydantic")


class CodeChunk(BaseModel):
    """Tek bir kod parçasının metadata'sı."""

    file: str = Field(..., description="Dosya yolu")
    function_name: str = Field(default="", description="Fonksiyon adı")
    class_name: str = Field(default="", description="Sınıf adı")
    chunk_type: str = Field(
        default="function", description="Parça tipi: function, class, method, module"
    )
    start_line: int = Field(..., ge=1, description="Başlangıç satırı")
    end_line: int = Field(..., ge=1, description="Bitiş satırı")
    text: str = Field(default="", description="Kod metni")
    docstring: str = Field(default="", description="Docstring")
    signature: str = Field(default="", description="Fonksiyon imzası")
    complexity: int = Field(default=0, ge=0, description="Cyclomatic complexity")
    language: str = Field(default="python", description="Programlama dili")
    dependencies: List[str] = Field(default_factory=list, description="Bağımlılıklar")
    imports: List[str] = Field(default_factory=list, description="Import'lar")
    callers: List[str] = Field(default_factory=list, description="Çağıran fonksiyonlar")
    extras: Dict[str, Any] = Field(default_factory=dict, description="Ek alanlar")

    @property
    def line_count(self) -> int:
        """Fonksiyonun satır sayısı."""
        return max(0, self.end_line - self.start_line)

    @property
    def is_empty(self) -> bool:
        """Kod metni boş mu?"""
        return not self.text.strip()


class MetadataContainer(BaseModel):
    """Tüm metadata chunk'larını içeren kapsayıcı."""

    chunks: List[CodeChunk] = Field(default_factory=list)
    total_files: int = Field(default=0)
    total_functions: int = Field(default=0)
    total_classes: int = Field(default=0)

    def by_file(self) -> Dict[str, List[CodeChunk]]:
        """Dosya adına göre chunk'ları grupla."""
        result: Dict[str, List[CodeChunk]] = {}
        for ch in self.chunks:
            result.setdefault(ch.file, []).append(ch)
        return result

    def by_function(self) -> Dict[str, List[CodeChunk]]:
        """Fonksiyon adına göre chunk'ları grupla."""
        result: Dict[str, List[CodeChunk]] = {}
        for ch in self.chunks:
            if ch.function_name:
                result.setdefault(ch.function_name, []).append(ch)
        return result


def validate_metadata(path: str = "./data/code_metadata.json") -> List[CodeChunk]:
    """code_metadata.json'u okuyup doğrular.

    Args:
        path: Metadata dosyasının yolu.

    Returns:
        Doğrulanmış CodeChunk listesi.

    Raises:
        FileNotFoundError: Dosya bulunamazsa.
        pydantic.ValidationError: Veri validasyonunda hata olursa.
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
