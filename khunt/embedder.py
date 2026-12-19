"""
Embedding module — code vectorization.
BGE-M3 (default) or any sentence-transformers model.

On the RTX 5090: BGE-M3 ~3 GB VRAM, batch=32, ~200 code pieces/s.

Author: Selim Keskin
"""

import logging
import os
import time
from typing import List, Optional

# Disable HuggingFace Hub telemetry and warnings (offline project)
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")

import numpy as np

try:
    import torch
except ImportError:  # torch is an optional dependency (embeddings extra)
    torch = None  # type: ignore[assignment]

from config import EmbedderConfig, get_config

logger = logging.getLogger(__name__)


class CodeEmbedder:
    """Code embedding engine.

    Uses instruction-aware BGE-M3 embedding.
    Different instruction prefixes are applied for code and queries.

    Usage:
        emb = CodeEmbedder()
        vectors = emb.encode_code(["def foo(): pass", "class Bar:"])
        query_vec = emb.encode_query("authentication logic")
    """

    _instance: Optional["CodeEmbedder"] = None
    _cfg: Optional[EmbedderConfig] = None
    _model: Optional[object] = None
    _loaded: bool = False

    def __new__(cls, config: Optional[EmbedderConfig] = None) -> "CodeEmbedder":
        """Singleton pattern: all modules share the same embedder instance.

        BGE-M3 on the GPU holds ~3 GB of VRAM — more than one instance = OOM.
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._cfg = None
            cls._instance._model = None
            cls._instance._loaded = False
        return cls._instance

    def __init__(self, config: Optional[EmbedderConfig] = None) -> None:
        if self._cfg is None:
            self._cfg = config or get_config().embedder
        self.cfg = self._cfg
        # _model ve _loaded zaten __new__'da ayarlandi

    def _load(self) -> None:
        """Load the model lazily. Fall back to CPU automatically when no GPU."""
        if self._loaded:
            return
        if os.getenv("LLM_DISABLED") == "1":
            logger.info("LLM_DISABLED=1 — Embedder suspended")
            self._loaded = True
            return
        import torch
        from sentence_transformers import SentenceTransformer

        # GPU check: switch to CPU when CUDA is missing
        device = self.cfg.device
        if device == "cuda" and not torch.cuda.is_available():
            logger.warning("CUDA not found, switching to CPU mode")
            device = "cpu"

        t0 = time.time()
        logger.info(f"loading embedding model: {self.cfg.model_name} @ {device}")
        self._model = SentenceTransformer(
            self.cfg.model_name,
            device=device,
        )
        self._loaded = True
        logger.info(f"model loaded ({time.time()-t0:.1f}s) | " f"device={device}, max_seq={self.cfg.max_seq_length}")

    def encode_code(
        self,
        texts: List[str],
        batch_size: Optional[int] = None,
        adaptive: bool = True,
    ) -> np.ndarray:
        """Vectorize code pieces.

        Args:
            texts: Kod metinleri listesi.
            batch_size: Batch size (None = from config).
            adaptive: If True, adjust batch size according to GPU VRAM.

        Returns:
            np.ndarray: (N, 1024) float32 vectors.
        """
        self._load()
        if self._model is None:
            raise RuntimeError("Embedder suspended (LLM_DISABLED=1)")
        bs = batch_size or self.cfg.batch_size

        if adaptive and self.cfg.device == "cuda" and batch_size is None:
            try:
                free_mem = torch.cuda.mem_get_info()[0] / (1024**3)  # GB
                # BGE-M3: ~3GB model + batch memory. Safe: 1GB per 32 batch items
                # max(1, ...) is critical: with <0.03 GB free VRAM int() returns 0,
                # encode(batch_size=0) raises ValueError (verified 23-10 10:18)
                safe_batch = max(1, min(bs, int(free_mem * 32)))
                if safe_batch < bs:
                    logger.info(f"Adaptive batch: {bs} -> {safe_batch} " f"(free VRAM: {free_mem:.1f}GB)")
                    bs = safe_batch
            except Exception as e:
                logger.debug(f"Adaptive batch failed: {e}")

        # BGE-M3 instruction: "Represent this code for retrieval: "
        prefixed = [f"Represent this code for retrieval: {t}" for t in texts]
        t0 = time.time()
        current_bs = bs
        while True:
            try:
                vectors = self._model.encode(  # type: ignore[attr-defined]
                    prefixed,
                    batch_size=current_bs,
                    show_progress_bar=False,
                    normalize_embeddings=self.cfg.normalize,
                )
                break
            except RuntimeError as e:
                # CUDA OOM: batch'i yariya indirip dene (llama-server VRAM dalgalaniyor)
                if "out of memory" not in str(e).lower() or current_bs <= 1:
                    raise
                logger.warning(
                    f"CUDA OOM (batch={current_bs}) — batch yariya indirildi "
                    f"({max(1, current_bs // 2)}) ve again denenecek"
                )
                torch.cuda.empty_cache()
                current_bs = max(1, current_bs // 2)
        elapsed = time.time() - t0
        logger.debug(
            f"Encoded {len(texts)} chunks in {elapsed:.2f}s "
            f"(batch={bs}, shape={vectors.shape}, rate={len(texts)/elapsed:.1f}/s)"
        )
        return vectors  # type: ignore[no-any-return]

    def encode_query(self, query: str) -> np.ndarray:
        """Query vektorlestir.

        Args:
            query: Kullanicinin natural language query.

        Returns:
            np.ndarray: (1024,) float32 vector.
        """
        self._load()
        if self._model is None:
            raise RuntimeError("Embedder suspended (LLM_DISABLED=1)")
        prefixed = f"Represent this query for retrieving relevant code: {query}"
        vec = self._model.encode(  # type: ignore[attr-defined]
            [prefixed],
            show_progress_bar=False,
            normalize_embeddings=self.cfg.normalize,
        )
        return vec[0]  # type: ignore[no-any-return]

    @property
    def dim(self) -> int:
        """Vector boyutu."""
        return 1024  # BGE-M3

    def unload(self) -> None:
        """Clear GPU memory."""
        if self._model is not None:
            del self._model
            self._model = None
            self._loaded = False
            torch.cuda.empty_cache()
            logger.info("Embedding model bellekten kaldirildi")
