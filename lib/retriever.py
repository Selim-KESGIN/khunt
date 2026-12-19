"""
Kod Retrieval v2 — Hibrit (BM25 + Vector) arama.

Kullanim:
    retriever = CodeRetriever()
    retriever.load_index()
    results = retriever.search("auth middleware", method="hybrid")
"""

import hashlib
import logging
import time
from collections import OrderedDict
from typing import Any, Dict, List, Optional

from bm25_index import BM25Index
from config import get_config
from embedder import CodeEmbedder
from hybrid_searcher import HybridSearcher
from vector_store import VectorStore

logger = logging.getLogger(__name__)


class LRUCache:
    """Basit LRU cache — in-memory sorgu onbellegi.

    Args:
        maxsize: Maksimum eleman sayisi (varsayilan 128).
        ttl: Sure (saniye), 0 ise sonsuz (varsayilan 300 = 5 dk).
    """

    def __init__(self, maxsize: int = 128, ttl: int = 300) -> None:
        self._cache: OrderedDict[str, tuple[Any, float]] = OrderedDict()
        self._maxsize = maxsize
        self._ttl = ttl
        self._hits = 0
        self._misses = 0

    def get(self, key: str) -> Optional[Any]:
        """Cache'den değer oku, TTL kontrolü yap."""
        if key in self._cache:
            value, timestamp = self._cache[key]
            if self._ttl > 0 and (time.time() - timestamp) > self._ttl:
                del self._cache[key]
                self._misses += 1
                return None
            self._cache.move_to_end(key)
            self._hits += 1
            return value
        self._misses += 1
        return None

    def put(self, key: str, value: Any) -> None:
        """Cache'e değer yaz, kapasite aşımında en eskiyi at."""
        if key in self._cache:
            self._cache.move_to_end(key)
        self._cache[key] = (value, time.time())
        if len(self._cache) > self._maxsize:
            self._cache.popitem(last=False)

    def clear(self) -> None:
        """Cache'i tamamen temizle."""
        self._cache.clear()
        self._hits = 0
        self._misses = 0

    @property
    def stats(self) -> Dict[str, Any]:
        """Cache hit/miss ve boyut istatistikleri."""
        total = self._hits + self._misses
        return {
            "hits": self._hits,
            "misses": self._misses,
            "size": len(self._cache),
            "hit_rate": round(self._hits / max(total, 1) * 100, 1),
        }


class CodeRetriever:
    """Hibrit kod arama motoru."""

    def __init__(
        self,
        cache_maxsize: int = 128,
        cache_ttl: int = 300,
        use_redis: bool = False,
        redis_url: Optional[str] = None,
    ) -> None:
        self.cfg = get_config()
        self.embedder = CodeEmbedder()
        self.store = VectorStore()
        self.bm25 = BM25Index()
        self.hybrid: Optional[HybridSearcher] = None
        self._query_cache = LRUCache(maxsize=cache_maxsize, ttl=cache_ttl)
        self._redis_cache: Optional[Any] = None
        if use_redis:
            default_url = "redis://localhost:6379"
            redis_url_to_use = redis_url or default_url
            self._init_redis(redis_url_to_use)

    def _init_redis(self, url: str) -> None:
        """Redis cache'yi baslat (varsa)."""
        try:
            import redis

            self._redis_cache = redis.from_url(url, decode_responses=True)
            self._redis_cache.ping()
            logger.info(f"Redis cache baslatildi: {url}")
        except ImportError:
            logger.warning("redis paketi kurulu degil: pip install redis")
        except Exception as e:
            logger.warning(f"Redis baglanamadi: {e}")

    def _redis_get(self, key: str) -> Optional[Any]:
        """Redis'den cache al."""
        if self._redis_cache is None:
            return None
        try:
            import json

            data = self._redis_cache.get(key)
            if data is None:
                return None
            return json.loads(data)
        except Exception as e:
            logger.debug(f"Redis get failed: {e}")
            return None

    def _redis_set(self, key: str, value: Any, ttl: int = 300) -> None:
        """Redis'e cache yaz."""
        if self._redis_cache is None:
            return
        try:
            import json

            self._redis_cache.setex(key, ttl, json.dumps(value))
        except Exception as e:
            logger.debug(f"Redis set failed: {e}")

    def load_index(self) -> bool:
        """Kod indeksini yükle, BM25'i oluştur veya geri yükle.

        LLM'siz mod: BM25 vektor sayisindan bagimsiz yuklenir (0 vektor + N dokuman
        gecerli bir durum; arama BM25-only devam eder).
        """
        _ = self.store.load()  # vektor katmani (BM25'den bagimsiz)
        # BM25 vektor sayisindan bagimsiz yuklenir (LLM'siz mod: 0 vektor + N dokuman gecerli)
        bm25_loaded = self._try_load_bm25()
        if not bm25_loaded:
            self._rebuild_bm25()
        if self.store.count > 0 or self.bm25.doc_count > 0:
            self.hybrid = HybridSearcher(self.bm25, self.store, self.embedder)
            return True
        return False

    def _try_load_bm25(self) -> bool:
        """Serialized BM25 index'i yuklemeyi dene."""
        import os

        bm25_path = os.path.splitext(self.cfg.index.index_path)[0] + "_bm25.json"
        if os.path.exists(bm25_path):
            try:
                self.bm25 = BM25Index.load(bm25_path)
                logger.info(
                    f"BM25 index yuklendi: {bm25_path} ({self.bm25.doc_count} dokuman)"
                )
                return True
            except Exception as e:
                logger.warning(f"BM25 yuklenemedi, yeniden olusturuluyor: {e}")
        return False

    def save_bm25(self) -> None:
        """BM25 index'i diska kaydet."""
        import os

        bm25_path = os.path.splitext(self.cfg.index.index_path)[0] + "_bm25.json"
        try:
            self.bm25.save(bm25_path)
            logger.info(f"BM25 index kaydedildi: {bm25_path}")
        except Exception as e:
            logger.warning(f"BM25 kaydedilemedi: {e}")

    def _rebuild_bm25(self) -> None:
        """BM25 index'ini metadata JSON'dan yeniden olustur."""
        import json
        import os

        meta_path = self.cfg.index.metadata_path
        if not os.path.exists(meta_path):
            logger.debug(
                f"BM25 yeniden olusturulmedi: metadata dosyasi yok ({meta_path})"
            )
            return
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                metadata = json.load(f)
            self.bm25 = BM25Index()
            self.bm25.index(metadata)
            self.save_bm25()
            logger.info(f"BM25 yeniden olusturuldu: {len(metadata)} dokuman")
        except Exception as e:
            logger.warning(f"BM25 yeniden olusturulamadi: {e}")

    def search(
        self,
        query: str,
        top_k: Optional[int] = None,
        method: str = "hybrid",
        language_filter: Optional[str] = None,
        enrich: bool = False,
        use_cache: bool = True,
    ) -> List[Dict[str, Any]]:
        """Hibrit kod araması: BM25 + vektör + cache + enrichment."""
        # LLM'siz mod: vektor store bos olsa da BM25 dokumani varsa arama devam eder
        if self.store.is_empty and self.bm25.doc_count == 0:
            return []

        # Cache denemesi (L1: LRU, L2: Redis)
        if use_cache:
            cache_key = self._cache_key(query, top_k, method, language_filter, enrich)
            cached = self._query_cache.get(cache_key)
            if cached is not None:
                return cached  # type: ignore[no-any-return]
            # L2: Redis cache
            redis_key = f"code-rag:query:{cache_key}"
            redis_cached = self._redis_get(redis_key)
            if redis_cached is not None:
                self._query_cache.put(cache_key, redis_cached)
                return redis_cached  # type: ignore[no-any-return]

        if self.hybrid is None:
            self.hybrid = HybridSearcher(self.bm25, self.store, self.embedder)
        results = self.hybrid.search(
            query,
            top_k=top_k or self.cfg.index.top_k,
            method=method,
            language_filter=language_filter,
        )
        if enrich and results:
            results = self._enrich_with_dependencies(results)

        # Cache'e kaydet (L1 + L2)
        if use_cache:
            self._query_cache.put(cache_key, results)
            if self._redis_cache is not None:
                redis_key = f"code-rag:query:{cache_key}"
                self._redis_set(redis_key, results, ttl=300)

        return results

    @staticmethod
    def _cache_key(
        query: str,
        top_k: Optional[int],
        method: str,
        language_filter: Optional[str],
        enrich: bool,
    ) -> str:
        """Sorgu cache anahtari olustur."""
        raw = f"{query}|{top_k}|{method}|{language_filter}|{enrich}"
        return hashlib.md5(raw.encode()).hexdigest()

    def clear_cache(self) -> None:
        """Sorgu onbellegini temizle."""
        self._query_cache.clear()

    @property
    def cache_stats(self) -> Dict[str, Any]:
        """Onbelleg istatistikleri."""
        return self._query_cache.stats

    def _enrich_with_dependencies(
        self, chunks: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Arama sonuclarina bagimlilik bilgisi ekle (Faz 1.2 RAG enrichment)."""
        try:
            from xref import CrossReference

            xref = CrossReference()
            if not xref.load():
                return chunks
            for chunk in chunks:
                fn = chunk.get("function_name", "")
                deps = chunk.get("dependencies", [])
                if fn:
                    callers = xref.who_calls(fn)
                    chunk["_callers"] = [
                        f"{c.get('function_name', '?')}()" for c in callers[:3]
                    ]
                    chunk["_deps"] = deps[:3]
                    if chunk["_callers"] or chunk["_deps"]:
                        chunk["_enriched"] = True
        except Exception:
            logger.debug("Context enrichment skipped — xref not available")
        return chunks

    def format_results(self, results: List[Dict[str, Any]], max_lines: int = 15) -> str:
        """Arama sonuçlarını okunabilir metne dönüştür."""
        if not results:
            return "Sonuc bulunamadi."
        lines = []
        for i, r in enumerate(results, 1):
            loc = f"{r['file']}:{r['start_line']}-{r['end_line']}"
            name = r.get("function_name", "") or r.get("class_name", "")
            lines.append(f"\n{'─'*60}")
            lines.append(f"[{i}] {loc}  (score: {r['score']:.4f}) | {name}")
            lines.append(
                f"    Language: {r.get('language', '?')}  "
                f"BM25: {r.get('bm25_score', 0):.3f}  "
                f"Vec: {r.get('vector_score', 0):.3f}"
            )
            lines.append(f"{'─'*60}")
            text_lines = r["text"].split("\n")
            if len(text_lines) > max_lines:
                text = "\n".join(text_lines[:max_lines])
                text += f"\n... ({len(text_lines) - max_lines} more lines)"
            else:
                text = r["text"]
            lines.append(text)
        return "\n".join(lines)

    def close(self) -> None:
        """Embedder modelini bellekten kaldır."""
        self.embedder.unload()
