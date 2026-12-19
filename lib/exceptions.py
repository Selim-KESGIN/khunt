"""
Code-RAG Pro — Özel Hata Tipleri.

Her hata tipi spesifik bir sorunu temsil eder. Geniş except blokları yerine
kullanılmalıdır.

Kullanim:
    from exceptions import RAGIndexError, RAGSearchError
    try:
        engine.index("/path")
    except RAGIndexError as e:
        logger.error(f"Indexleme hatasi: {e}")
"""

import os
from pathlib import Path
from typing import Optional


class RAGError(Exception):
    """Base exception for all Code-RAG errors."""

    def __init__(self, message: str, code: Optional[str] = None):
        self.code = code
        super().__init__(message)


# ============================================================
# Indexleme Hataları
# ============================================================


class RAGIndexError(RAGError):
    """Index oluşturma veya yükleme sırasında oluşan hatalar."""


class RAGChunkError(RAGIndexError):
    """Kod parçalama (chunking) sırasında oluşan hatalar."""


class RAGEmbeddingError(RAGIndexError):
    """Embedding modelinden kaynaklanan hatalar."""


# ============================================================
# Arama Hataları
# ============================================================


class RAGSearchError(RAGError):
    """Arama sorguları sırasında oluşan hatalar."""


class RAGRetrievalError(RAGSearchError):
    """Relevan kod parçaları bulunamadığında."""


# ============================================================
# LLM Hataları
# ============================================================


class LLMError(RAGError):
    """LLM bağlantısı veya yanıt hatası."""


class LLMConnectionError(LLMError):
    """LLM'e bağlantı kurulamadığında."""


class LLMRateLimitError(LLMError):
    """API rate limit aşıldığında."""


# ============================================================
# Güvenlik Hataları
# ============================================================


class AuthError(RAGError):
    """Kimlik doğrulama hataları."""


class PathTraversalError(RAGError):
    """Dosya yolu manipülasyonu tespit edildiğinde."""

    def __init__(self, path: str, message: str = "Forbidden path traversal detected"):
        self.path = path
        super().__init__(message)


def validate_path(user_path: str, base_dir: Optional[str] = None) -> Path:
    """Kullanici girdisinden gelen dosya yolunu path traversal'a karsi kontrol et.

    Args:
        user_path: Kullanici tarafindan gelen dosya yolu.
        base_dir: Izin verilen temel dizin (None ise kontrol yapilmiyor).

    Returns:
        Gecerli Path nesnesi.

    Raises:
        PathTraversalError: Yolu base_dir disina cikmaya calisiyorsa.
    """
    resolved = Path(user_path).resolve()
    if base_dir is not None:
        base = Path(base_dir).resolve()
        try:
            resolved.relative_to(base)
        except ValueError:
            raise PathTraversalError(
                user_path, f"Path traversal: {user_path} is outside {base}"
            )
    # Symlink kontrolu: resolved yolu ile orijinal yolu karsilastir
    real_path = os.path.realpath(user_path)
    if resolved != Path(real_path).resolve():
        raise PathTraversalError(
            user_path, f"Symlink path traversal: {user_path} -> {real_path}"
        )
    return resolved


class PromptInjectionError(RAGError):
    """LLM prompt injection tespit edildiğinde."""

    def __init__(
        self, query: str, message: str = "Potential prompt injection detected"
    ):
        self.query = query
        super().__init__(message)


# ============================================================
# Yapılandırma Hataları
# ============================================================


class ConfigError(RAGError):
    """Yapılandırma hataları."""


class MissingConfigError(ConfigError):
    """Gerekli yapılandırma eksik olduğunda."""
