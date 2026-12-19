"""
Hibrit Arama Motoru — BM25 + Vector + RRF Fusion.

BM25 keyword aramasi ile FAISS vektor aramasini Reciprocal Rank
Fusion (RRF) ile birlestirir.

Pipeline:
    1. Sorgu → BM25 search → top 50 aday
    2. Sorgu → BGE-M3 encode → FAISS cosine → top 50 aday
    3. RRF: score = Σ 1/(k + rank_i), k=60
    4. RRF skoruna gore sirala → top-k

Kullanim:
    from bm25_index import BM25Index
    from vector_store import VectorStore
    from embedder import CodeEmbedder

    hybrid = HybridSearcher(bm25, store, embedder)
    results = hybrid.search("JWT authentication", top_k=10)
"""

import gc
import logging
import time
from typing import Any, Dict, List, Optional, Tuple

from bm25_index import BM25Index
from embedder import CodeEmbedder
from vector_store import VectorStore

logger = logging.getLogger(__name__)


class HybridSearcher:
    """BM25 + Vector hibrit arama.

    RRF (Reciprocal Rank Fusion) ile iki siralamayi birlestirir.
    k=60: standart RRF sabiti.

    Kullanim:
        searcher = HybridSearcher(bm25_index, vector_store, embedder)
        results = searcher.search("query text", top_k=10, method="hybrid")
        # method: "hybrid", "vector", "bm25"
    """

    def __init__(
        self,
        bm25: BM25Index,
        vector_store: VectorStore,
        embedder: CodeEmbedder,
        rrf_k: int = 60,
    ):
        self.bm25 = bm25
        self.store = vector_store
        self.embedder = embedder
        self.rrf_k = rrf_k

    def search(
        self,
        query: str,
        top_k: int = 10,
        method: str = "hybrid",
        language_filter: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Hibrit arama.

        Args:
            query: Arama sorgusu.
            top_k: Donulecek sonuc sayisi.
            method: "hybrid" | "vector" | "bm25".
            language_filter: Dile gore filtre.

        Returns:
            Her sonuc: {score, text, file, start_line, ..., bm25_score, vector_score}
        """
        t0 = time.time()

        if method == "bm25":
            results = self._bm25_only(query, top_k, language_filter)
        elif method == "vector":
            results = self._vector_only(query, top_k, language_filter)
        else:  # hybrid
            results = self._hybrid(query, top_k, language_filter)

        elapsed = (time.time() - t0) * 1000
        logger.info(f"Hibrit arama: {len(results)} sonuc, {elapsed:.1f}ms [{method}]")
        gc.collect()
        return results

    # ------------------------------------------------------------------
    # Search Methods
    # ------------------------------------------------------------------

    def _hybrid(
        self, query: str, top_k: int, lang_filter: Optional[str]
    ) -> List[Dict[str, Any]]:
        """BM25 + Vector RRF fusion."""
        candidate_k = max(top_k * 5, 50)

        # BM25
        bm25_results = self.bm25.search(query, top_k=candidate_k)

        # Vector
        try:
            qv = self.embedder.encode_query(query)
            vec_results = self.store.search(qv, top_k=candidate_k)
        except Exception as e:
            logger.warning(f"Vector search hatasi, sadece BM25: {e}")
            vec_results = []

        # Vector sonuclara index ata (metadata uzerinden)
        vec_metadata = []
        for vr in vec_results:
            vec_metadata.append(
                {
                    "idx": self._find_metadata_index(vr),
                    "score": vr.get("score", 0),
                    "meta": vr,
                }
            )

        # RRF fusion
        rrf_scores: Dict[int, Tuple[float, float, float]] = {}
        # {metadata_idx: (rrf, bm25_score, vector_score)}

        for rank, (idx, bm25_s) in enumerate(bm25_results):
            if idx not in rrf_scores:
                rrf_scores[idx] = (0.0, bm25_s, 0.0)
            rrf = rrf_scores[idx][0] + 1.0 / (self.rrf_k + rank + 1)
            rrf_scores[idx] = (rrf, bm25_s, rrf_scores[idx][2])

        for rank, vm in enumerate(vec_metadata):
            idx = vm["idx"]
            if idx < 0:
                continue
            if idx not in rrf_scores:
                rrf_scores[idx] = (0.0, 0.0, vm["score"])
            rrf = rrf_scores[idx][0] + 1.0 / (self.rrf_k + rank + 1)
            rrf_scores[idx] = (rrf, rrf_scores[idx][1], vm["score"])

        # RRF skoruna gore sirala
        sorted_items = sorted(rrf_scores.items(), key=lambda x: x[1][0], reverse=True)

        # Sonuclari olustur
        results = []
        seen = set()
        for idx, (rrf, bm25_s, vec_s) in sorted_items:
            meta = self.bm25.get_metadata(idx)
            if not meta:
                continue

            # Dil filtresi
            if lang_filter and meta.get("language") != lang_filter:
                continue

            # Dedup
            key = (meta.get("file", ""), meta.get("function_name", ""))
            if key in seen:
                continue
            seen.add(key)

            meta["score"] = round(rrf, 4)
            meta["bm25_score"] = round(bm25_s, 4)
            meta["vector_score"] = round(vec_s, 4)
            results.append(meta)

            if len(results) >= top_k:
                break

        return results

    def _vector_only(
        self, query: str, top_k: int, lang_filter: Optional[str]
    ) -> List[Dict[str, Any]]:
        """Sadece vektor aramasi."""
        try:
            qv = self.embedder.encode_query(query)
            results = self.store.search(qv, top_k=top_k * 3)
        except Exception as e:
            logger.debug(f"Vector search failed: {e}")
            return []

        filtered = []
        seen = set()
        for r in results:
            if lang_filter and r.get("language") != lang_filter:
                continue
            key = (r.get("file", ""), r.get("function_name", ""))
            if key not in seen:
                seen.add(key)
                filtered.append(r)
                if len(filtered) >= top_k:
                    break
        return filtered

    def _bm25_only(
        self, query: str, top_k: int, lang_filter: Optional[str]
    ) -> List[Dict[str, Any]]:
        """Sadece BM25 aramasi."""
        bm25_results = self.bm25.search(query, top_k=top_k * 3)

        results = []
        seen = set()
        for idx, score in bm25_results:
            meta = self.bm25.get_metadata(idx)
            if not meta:
                continue
            if lang_filter and meta.get("language") != lang_filter:
                continue
            key = (meta.get("file", ""), meta.get("function_name", ""))
            if key in seen:
                continue
            seen.add(key)
            meta["score"] = round(score, 4)
            meta["bm25_score"] = round(score, 4)
            meta["vector_score"] = 0.0
            results.append(meta)
            if len(results) >= top_k:
                break
        return results

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _find_metadata_index(self, vec_result: Dict[str, Any]) -> int:
        """Vector store sonucunun BM25 metadata index'ini bul.

        Dosya yolu + baslangic satiri eslesmesi ile.
        """
        file_path = vec_result.get("file", "")
        start = vec_result.get("start_line", 0)
        text = vec_result.get("text", "")

        for i in range(self.bm25.doc_count):
            meta = self.bm25.get_metadata(i)
            if meta.get("file") == file_path and meta.get("start_line") == start:
                return i

        # Fallback: metin icerik eslesmesi (ilk 50 karakter)
        text_prefix = text[:50] if text else ""
        if text_prefix:
            for i in range(self.bm25.doc_count):
                meta = self.bm25.get_metadata(i)
                if meta.get("text", "")[:50] == text_prefix:
                    return i

        return -1
