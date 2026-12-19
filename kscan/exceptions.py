"""
Code-RAG Pro — Özel Hata Tipleri.

Each error type represents a specific problem. Instead of broad except blocks
should be used instead.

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
# Indexing errors
# ============================================================


class RAGIndexError(RAGError):
    """Errors raised while building or loading the index."""


class RAGChunkError(RAGIndexError):
    """Errors raised during code chunking."""


class RAGEmbeddingError(RAGIndexError):
    """Embedding modelinden kaynaklanan hatalar."""


# ============================================================
# Search errors
# ============================================================


class RAGSearchError(RAGError):
    """Errors raised during search queries."""


class RAGRetrievalError(RAGSearchError):
    """Raised when no relevant code pieces are found."""


# ============================================================
# LLM errors
# ============================================================


class LLMError(RAGError):
    """LLM connection or response error."""


class LLMConnectionError(LLMError):
    """Raised when the LLM is unreachable."""


class LLMRateLimitError(LLMError):
    """Raised when the API rate limit is exceeded."""


# ============================================================
# Security errors
# ============================================================


class AuthError(RAGError):
    """Authentication errors."""


class PathTraversalError(RAGError):
    """Raised when file-path manipulation is detected."""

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
            raise PathTraversalError(user_path, f"Path traversal: {user_path} is outside {base}")
    # Symlink kontrolu: resolved yolu ile orijinal yolu karsilastir
    real_path = os.path.realpath(user_path)
    if resolved != Path(real_path).resolve():
        raise PathTraversalError(user_path, f"Symlink path traversal: {user_path} -> {real_path}")
    return resolved


class PromptInjectionError(RAGError):
    """Raised when LLM prompt injection is detected."""

    def __init__(self, query: str, message: str = "Potential prompt injection detected"):
        self.query = query
        super().__init__(message)


# ============================================================
# Configuration errors
# ============================================================


class ConfigError(RAGError):
    """Configuration errors."""


class MissingConfigError(ConfigError):
    """Raised when required configuration is missing."""
