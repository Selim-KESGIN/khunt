"""
Code-RAG Pro — central configuration.
Optimized for the RTX 5090 32 GB VRAM.

Usage:
    from config import get_config
    cfg = get_config()

Author: Selim Keskin
"""

import os
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    # dotenv not installed — env vars must be set manually in shell
    _dotenv_available = False


def _default_embed_model() -> str:
    """Embedding model yolu: env > yerel dizin (varsa) > HF hub name (yerel cache)."""
    env = os.getenv("EMBEDDER_MODEL")
    if env:
        return env
    local = "/home/gm/_ai_models/bge-m3"
    return local if Path(local).exists() else "BAAI/bge-m3"


@dataclass
class EmbedderConfig:
    """Embedding model ayarlari."""

    # BGE-M3: multiple dil + kod anlama — RTX 5090'da ~3 GB VRAM
    model_name: str = _default_embed_model()
    device: str = os.getenv("EMBEDDER_DEVICE", "cuda")
    batch_size: int = int(os.getenv("EMBEDDER_BATCH", "8"))
    max_seq_length: int = int(os.getenv("EMBEDDER_MAX_SEQ", "8192"))
    normalize: bool = True


@dataclass
class LLMConfig:
    """LLM servis ayarlari — OpenAI-compatible API (llama-cpp, vLLM, Ollama).

    Not: Proje kendi LLM sunucusu baslatmaz. Dismdan baslatilmis a sunucu uses.
    Default port: 8080
    """

    base_url: str = os.getenv("LLM_BASE_URL", os.getenv("VLLM_BASE_URL", "http://localhost:8080/v1"))
    model_name: str = os.getenv("LLM_MODEL", os.getenv("VLLM_MODEL", "qwen2.5-coder-14b-instruct-q8_0.gguf"))
    max_tokens: int = int(os.getenv("LLM_MAX_TOKENS", os.getenv("VLLM_MAX_TOKENS", "8192")))
    temperature: float = float(os.getenv("LLM_TEMPERATURE", os.getenv("VLLM_TEMPERATURE", "0.1")))
    timeout: int = int(os.getenv("LLM_TIMEOUT", os.getenv("VLLM_TIMEOUT", "300")))

    # Reasoning model mi? (llama-cpp'de reasoning_content dondurur)
    is_reasoning: bool = os.getenv("LLM_IS_REASONING", "0") == "1"


@dataclass
class ChunkConfig:
    """Kod chunking ayarlari."""

    max_chunk_lines: int = int(os.getenv("CHUNK_MAX_LINES", "200"))
    min_chunk_lines: int = int(os.getenv("CHUNK_MIN_LINES", "10"))
    overlap_lines: int = int(os.getenv("CHUNK_OVERLAP", "20"))
    # Hangi file uzantilari indexlenecek
    extensions: list[str] = field(
        default_factory=lambda: [
            ".py",
            ".js",
            ".ts",
            ".tsx",
            ".jsx",
            ".go",
            ".rs",
            ".java",
            ".cpp",
            ".c",
            ".h",
            ".rb",
            ".php",
            ".swift",
            ".kt",
            ".scala",
            ".sql",
            ".sh",
            ".bash",
            ".yaml",
            ".yml",
            ".toml",
            ".json",
            ".md",
            ".rst",
        ]
    )
    # Hangi dizinler atlanacak
    exclude_dirs: list[str] = field(
        default_factory=lambda: [
            "__pycache__",
            ".git",
            ".venv",
            "venv",
            "node_modules",
            ".pytest_cache",
            ".mypy_cache",
            ".ruff_cache",
            "dist",
            "build",
            ".cache",
            ".next",
            "target",
            "data",
            "logs",
            "models",
            "docs",
            "tests/generated",
        ]
    )


@dataclass
class IndexConfig:
    """FAISS index ayarlari."""

    index_path: str = os.getenv("INDEX_PATH", "./data/code_index.faiss")
    metadata_path: str = os.getenv("META_PATH", "./data/code_metadata.json")
    # FAISS index type: "Flat" (exact) or "IVF" (fast, approximate)
    index_type: str = os.getenv("INDEX_TYPE", "Flat")
    # nlist for IVF (number of clusters)
    ivf_nlist: int = int(os.getenv("IVF_NLIST", "100"))
    # Top-k retrieval
    top_k: int = int(os.getenv("TOP_K", "10"))
    # Vector boyutu (BGE-M3 = 1024)
    vector_dim: int = 1024


@dataclass
class AppConfig:
    """Union of all configurations."""

    embedder: EmbedderConfig = field(default_factory=EmbedderConfig)
    llm: LLMConfig = field(default_factory=LLMConfig)
    chunk: ChunkConfig = field(default_factory=ChunkConfig)
    index: IndexConfig = field(default_factory=IndexConfig)

    project_root: Path = field(default_factory=lambda: Path(__file__).parent)
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    def __post_init__(self) -> None:
        (self.project_root / "data").mkdir(exist_ok=True)
        (self.project_root / "logs").mkdir(exist_ok=True)
        (self.project_root / "models").mkdir(exist_ok=True)


_config_lock = threading.Lock()
_config: Optional[AppConfig] = None


def get_config(reset: bool = False) -> AppConfig:
    """Global config instance (singleton).

    Args:
        reset: True ise mevcut config'i silip new a instance dondurur.
               Testlerde ve config degisikliklerinde kullanilir.

    Example:
        cfg = get_config()           # Normal usage
        cfg = get_config(reset=True) # Testlerde new instance
    """
    global _config
    with _config_lock:
        if reset or _config is None:
            _config = AppConfig()
        return _config
