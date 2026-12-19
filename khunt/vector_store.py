"""
FAISS tabanli in-memory vector store + metadata yonetimi.
Disk kaliciligi: index + metadata JSON olarak saklanir.

Usage:
    store = VectorStore()
    store.add(vectors, metadatas)
    results = store.search(query_vector, top_k=10)
    store.save()

Author: Selim Keskin
"""

import json
import logging
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np

try:
    import filelock
except ImportError:
    filelock = None  # type: ignore[assignment]

from config import get_config

logger = logging.getLogger(__name__)


class VectorStore:
    """FAISS tabanli bellek-ici vector deposu.

    On the RTX 5090: GPU FAISS searches ~10x faster.
    CPU FAISS fallback: otomatik.

    Disk kaliciligi:
        - .faiss dosyasi: FAISS binary index
        - .json dosyasi: metadata (file yolu, chunk metni, line numarasi)
    """

    def __init__(self) -> None:
        self.cfg = get_config().index
        self._index: Optional[Any] = None  # FAISS index
        self._metadata: List[Dict[str, Any]] = []  # chunk metadata listesi
        self._use_gpu = False
        self._gpu_res: Optional[Any] = None

    # ------------------------------------------------------------------
    # FAISS Index Yonetimi
    # ------------------------------------------------------------------

    _IVF_AUTO_THRESHOLD = 10_000  # automatic flat->IVF switch threshold

    def _create_index(self, dim: int, force_ivf: bool = False) -> None:
        """Create a FAISS index (Flat or IVF).

        Args:
            dim: Vector boyutu.
            force_ivf: True ise IVF kullan (auto threshold'a ragmen).
        """
        try:
            import faiss
        except ImportError:
            raise ImportError(
                "faiss is not installed. Install it: pip install faiss-gpu  (for GPU)\n"
                "or: pip install faiss-cpu  (CPU fallback)"
            )

        use_ivf = force_ivf or self.cfg.index_type == "IVF"

        if use_ivf:
            quantizer = faiss.IndexFlatIP(dim)
            self._index = faiss.IndexIVFFlat(quantizer, dim, self.cfg.ivf_nlist)
            self._index.nprobe = 10
            logger.info(f"FAISS IVF index olusturuldu: dim={dim}, nlist={self.cfg.ivf_nlist}")
        else:
            self._index = faiss.IndexFlatIP(dim)
            logger.info(f"FAISS Flat index olusturuldu: dim={dim}")

        # GPU'ya tasimayi dene
        try:
            gpu_res = faiss.StandardGpuResources()
            self._index = faiss.index_cpu_to_gpu(gpu_res, 0, self._index)
            self._use_gpu = True
            self._gpu_res = gpu_res
            logger.info("FAISS GPU modunda")
        except Exception:
            logger.info("FAISS CPU modunda (GPU bulunamadi)")

    def _should_switch_to_ivf(self) -> bool:
        """Return True when the vector count exceeds the IVF threshold."""
        if self._index is None:
            return False
        ntotal = self._index.ntotal
        if ntotal > self._IVF_AUTO_THRESHOLD:
            logger.info(
                f"FAISS: {ntotal} vectors > threshold {self._IVF_AUTO_THRESHOLD}, " "switching to IVF is recommended"
            )
            return True
        return False

    def upgrade_to_ivf(self, dim: int) -> None:
        """Convert the flat index to IVF (requires a rebuild).

        Args:
            dim: Vector boyutu.
        """
        if self._index is None:
            return
        ntotal = self._index.ntotal
        logger.info(f"FAISS: Flat -> IVF upgrade ({ntotal} vector)")
        self._create_index(dim, force_ivf=True)

    def add(self, vectors: np.ndarray, metadatas: List[Dict[str, Any]]) -> int:
        """Add vectors and metadata.

        Args:
            vectors: (N, D) float32 numpy array.
            metadatas: N adet metadata sozlugu.
                Each entry: {file, chunk_idx, start_line, end_line,
                           language, function_name, class_name, text}

        Returns:
            int: Toplam vector sayisi.
        """
        vectors = np.asarray(vectors, dtype=np.float32)

        if self._index is None:
            self._create_index(vectors.shape[1])

        # IVF ise egit (ilk sefer)
        if self._index is not None and hasattr(self._index, "is_trained") and not self._index.is_trained:
            logger.info(f"FAISS IVF egitiliyor: {vectors.shape[0]} vector")
            self._index.train(vectors)

        if self._index is not None:
            self._index.add(vectors)
        self._metadata.extend(metadatas)
        logger.info(f"Eklendi: {len(metadatas)} chunk (toplam={self._index.ntotal if self._index is not None else 0})")
        return int(self._index.ntotal if self._index is not None else 0)

    def search(self, query_vector: np.ndarray, top_k: Optional[int] = None) -> List[Dict[str, Any]]:
        """Search for the nearest vectors.

        Args:
            query_vector: (D,) float32 query vector.
            top_k: Donulecek sonuc sayisi.

        Returns:
            Her sonuc: {score, file, start_line, end_line, text, ...}
        """
        if self._index is None or self._index.ntotal == 0:
            return []

        k = min(top_k or self.cfg.top_k, self._index.ntotal)
        query = np.asarray([query_vector], dtype=np.float32)

        t0 = time.time()
        scores, indices = self._index.search(query, k)
        elapsed = (time.time() - t0) * 1000

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < 0 or idx >= len(self._metadata):
                continue
            meta = dict(self._metadata[idx])
            meta["score"] = float(score)
            results.append(meta)

        logger.debug(f"Search: {len(results)} sonuc, {elapsed:.1f}ms")
        return results

    # ------------------------------------------------------------------
    # Disk Kaliciligi
    # ------------------------------------------------------------------

    def save(self, index_path: Optional[str] = None, meta_path: Optional[str] = None) -> None:
        """Index ve metadata'yi diske save."""
        # FAISS index (do not write the file without vectors: _index stays None in LLM-free mode)
        if self._index is None:
            logger.info("FAISS yazilmedi: vector none (BM25-only mod)")
        else:
            self._save_faiss(index_path)

        # Metadata JSON
        self._save_metadata(meta_path)

        return

    def _save_faiss(self, index_path: Optional[str] = None) -> None:
        """Write the FAISS index to disk (with filelock)."""
        try:
            import faiss
        except ImportError:
            logger.error("faiss is not installed, could not save")
            return

        ip = index_path or self.cfg.index_path
        cpu_index = self._index
        if self._use_gpu:
            cpu_index = faiss.index_gpu_to_cpu(self._index)  # type: ignore[arg-type]

        # safe writes with file locking
        if filelock:
            lock_path = ip + ".lock"
            with filelock.FileLock(lock_path, timeout=30):
                faiss.write_index(cpu_index, str(ip))  # type: ignore[arg-type]
        else:
            faiss.write_index(cpu_index, str(ip))  # type: ignore[arg-type]
        logger.info(f"FAISS index kaydedildi: {ip} ({self._index.ntotal if self._index is not None else 0} vector)")

    def _save_metadata(self, meta_path: Optional[str] = None) -> None:
        """Write the metadata JSON to disk (with filelock)."""
        mp = meta_path or self.cfg.metadata_path
        Path(mp).parent.mkdir(parents=True, exist_ok=True)
        if filelock:
            meta_lock_path = mp + ".lock"
            with filelock.FileLock(meta_lock_path, timeout=30):
                with open(mp, "w", encoding="utf-8") as f:
                    json.dump(self._metadata, f, indent=2, ensure_ascii=False)
        else:
            with open(mp, "w", encoding="utf-8") as f:
                json.dump(self._metadata, f, indent=2, ensure_ascii=False)
        logger.info(f"Metadata kaydedildi: {mp} ({len(self._metadata)} kayit)")

    def load(self, index_path: Optional[str] = None, meta_path: Optional[str] = None) -> bool:
        """Index ve metadata'yi diskten yukle.

        Returns:
            bool: Basarili ise True.
        """
        try:
            import faiss
        except ImportError:
            logger.error("faiss is not installed, could not be loaded")
            return False

        ip = index_path or self.cfg.index_path
        mp = meta_path or self.cfg.metadata_path

        if not Path(ip).exists():
            # LLM'siz/BM25-only modda bu normal durumdur; state 'status' komutu shows.
            logger.debug(f"FAISS index dosyasi none (BM25-only modda normal): {ip}")
            return False

        self._index = faiss.read_index(str(ip))
        if self._index is None:
            logger.warning(f"FAISS file is invalid or empty: {ip} (vector layer closed)")
            return False
        logger.info(f"FAISS index yuklendi: {ip} ({self._index.ntotal} vector)")

        # GPU'ya tasi
        try:
            gpu_res = faiss.StandardGpuResources()
            self._index = faiss.index_cpu_to_gpu(gpu_res, 0, self._index)
            self._use_gpu = True
            self._gpu_res = gpu_res
        except Exception as e:
            logger.debug(f"GPU transfer failed, using CPU: {e}")
            self._use_gpu = False

        # Metadata
        if Path(mp).exists():
            with open(mp, "r", encoding="utf-8") as f:
                self._metadata = json.load(f)
            logger.info(f"Metadata yuklendi: {mp} ({len(self._metadata)} kayit)")

        return True

    @property
    def count(self) -> int:
        return self._index.ntotal if self._index else 0

    @property
    def is_empty(self) -> bool:
        return self.count == 0
