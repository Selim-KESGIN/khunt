"""
Code indexing module v2.
AST-bazli Python parser + regex fallback + incremental + BM25.

Usage:
    indexer = CodeIndexer()
    indexer.index("/path")                 # Tam index
    indexer.index("/path", incremental=True)  # Only degisenler

Author: Selim Keskin
"""

import json
import logging
import time
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

try:
    import filelock
except ImportError:
    filelock = None  # type: ignore[assignment]

from bm25_index import BM25Index
from code_parser import CodeParser
from config import get_config
from embedder import CodeEmbedder
from vector_store import VectorStore

logger = logging.getLogger(__name__)

# Regex chunker (for non-AST languages) — imported from code_parser.py
# edilemiyorsa here tanimla
try:
    from code_parser import CodeParser as _Parser
except ImportError:
    _Parser = None  # type: ignore


class CodeIndexer:
    """Kod tabanini scans, chunk'lar, embed eder ve tum index'lere adds."""

    HASH_CACHE_PATH = "./data/file_hashes.json"

    def __init__(self) -> None:
        self.cfg = get_config()
        self.parser = CodeParser(
            max_chunk_lines=self.cfg.chunk.max_chunk_lines,
            min_chunk_lines=self.cfg.chunk.min_chunk_lines,
        )
        self.embedder = CodeEmbedder()
        self.store = VectorStore()
        self.bm25 = BM25Index()

    def index(
        self,
        root_dir: str,
        glob_pattern: Optional[str] = None,
        batch_size: int = 64,
        incremental: bool = False,
        parallel: bool = False,
        num_workers: int = 4,
    ) -> Dict[str, Any]:
        """Kod dizinini indexler.

        Args:
            root_dir: Indexlenecek dizin
            glob_pattern: Dosya filtresi (opsiyonel)
            batch_size: Embed batch boyutu
            incremental: True ise only degisen files
            parallel: if True, index in parallel with multiprocessing
            num_workers: Paralel isci sayisi

        Returns:
            Indexleme sonucu dict
        """
        root = Path(root_dir).resolve()
        if not root.exists():
            return {"error": f"Dizin bulunamadi: {root_dir}"}
        t0 = time.time()
        errors: List[str] = []

        if incremental:
            self._load_existing_index()
        else:
            # Tam index: bellek ici state sifirla. Same instance'da art arda
            # index() cagrisinda (watch/SDK/cift index) BM25 ve store metadata
            # birikir -> duplicate chunk'lari diske author.
            self.bm25 = BM25Index()
            self.store = VectorStore()

        hash_cache = self._load_hash_cache() if incremental else {}
        logger.info(f"Indexleme basladi: {root}" + (" [incremental]" if incremental else ""))
        # sorted: rglob order file sistemine bagli (scandir) — metadata JSON'unun
        # the file list is sorted to stay byte-deterministic (cache key)
        # (23-10 10:20 dogrulandi: sirasiz walk'ta hash run'lara gore changed)
        all_files = sorted(self._walk_files(root, glob_pattern))
        logger.info(f"Bulunan file: {len(all_files)}")

        files_to_index, files_skipped = self._filter_changed_files(all_files, hash_cache, incremental)

        if parallel and len(files_to_index) > num_workers:
            files_processed, chunks_total = self._process_files_parallel(
                files_to_index, batch_size, errors, num_workers
            )
        else:
            files_processed, chunks_total = self._process_files_in_batches(files_to_index, batch_size, errors)

        # IVF auto-switch: warn when the vector count crosses the threshold
        if chunks_total > 0 and self.store._should_switch_to_ivf():
            logger.warning(
                f"index of {self.store.count} vectors exceeds the limit; IVF recommended. "
                "set index_type=IVF in the config or call store.upgrade_to_ivf()."
            )

        if chunks_total > 0:
            self.store.save()
            self._persist_bm25_if_needed()
            self._save_hash_cache({str(fp): self.parser.compute_file_hash(fp) for fp in all_files})

        elapsed = time.time() - t0
        return {
            "files": files_processed,
            "skipped": files_skipped,
            "chunks": chunks_total,
            "time_seconds": round(elapsed, 1),
            "files_per_second": (round(files_processed / elapsed, 1) if elapsed > 0 else 0),
            "errors": len(errors),
        }

    def _persist_bm25_if_needed(self) -> None:
        """LLM'siz mod: vector katmani kapaliysa BM25'i diske kalici kilar.

        If _index is None, no vectors were written; with its metadata, BM25
        standart yola (retriever'in _try_load_bm25 path'i) kaydedilmezse
        leaves no search layer behind.
        """
        if self.store._index is not None or self.bm25.doc_count == 0:
            return
        import json
        import os

        bm25_path = os.path.splitext(self.cfg.index.index_path)[0] + "_bm25.json"
        os.makedirs(os.path.dirname(bm25_path) or ".", exist_ok=True)
        self.bm25.save(bm25_path)
        logger.info(f"BM25 kalici kildi (BM25-only mod): {bm25_path}")

        # Metadata JSON da doldurulur: BugScanner / AnalyzerContext / PDF report
        # metadata uzerinden calisir. LLM'siz modda empty metadata = sessiz 0 sonuc.
        meta_path = self.cfg.index.metadata_path
        os.makedirs(os.path.dirname(meta_path) or ".", exist_ok=True)
        metadatas = [self.bm25.get_metadata(i) for i in range(self.bm25.doc_count)]
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(metadatas, f, ensure_ascii=False)
        logger.info(f"Metadata dolduruldu (BM25-only mod): {meta_path} ({len(metadatas)} chunk)")

    async def async_index(
        self,
        root_dir: str,
        glob_pattern: Optional[str] = None,
        batch_size: int = 64,
        incremental: bool = False,
    ) -> Dict[str, Any]:
        """Kod dizinini async olarak indexler (event loop'i block etmez).

        Args:
            root_dir: Indexlenecek dizin
            glob_pattern: Dosya filtresi (opsiyonel)
            batch_size: Embed batch boyutu
            incremental: True ise only degisen files

        Returns:
            Indexleme sonucu dict
        """
        import asyncio

        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None,
            self.index,
            root_dir,
            glob_pattern,
            batch_size,
            incremental,
            False,
            4,
        )
        return result

    def _load_existing_index(self) -> None:
        """Incremental modda mevcut index'i yukle."""
        self.store.load()
        if self.store.count > 0:
            self.bm25 = BM25Index()
            import json

            try:
                with open(self.cfg.index.metadata_path) as f:
                    self.bm25.index(json.load(f))
            except FileNotFoundError:
                logger.debug("BM25 index file not found, will rebuild")
            except Exception as e:
                logger.warning(f"Mevcut index yuklenirken error: {e}")

    def _filter_changed_files(
        self,
        all_files: list[Path],
        hash_cache: Dict[str, str],
        incremental: bool,
    ) -> Tuple[list[Path], int]:
        """Degisen files bul, degismeyenleri skip."""
        files_to_index = []
        files_skipped = 0
        for fp in all_files:
            key = str(fp)
            h = self.parser.compute_file_hash(fp)
            if incremental and key in hash_cache and hash_cache[key] == h:
                files_skipped += 1
                continue
            files_to_index.append(fp)
        if incremental:
            logger.info(f"Incremental: {len(files_to_index)} degisen, {files_skipped} skipped")
        return files_to_index, files_skipped

    def _process_files_in_batches(
        self,
        files_to_index: list[Path],
        batch_size: int,
        errors: List[str],
    ) -> Tuple[int, int]:
        """Dosyalari batch'ler halinde isle ve embed et."""
        files_processed = 0
        chunks_total = 0
        chunk_batch: list[Dict[str, Any]] = []
        texts_batch: list[str] = []
        for i, file_path in enumerate(files_to_index):
            try:
                for ch in self.parser.parse_file(file_path):
                    chunk_batch.append(ch)
                    texts_batch.append(ch["text"])
                files_processed += 1
                if len(texts_batch) >= batch_size:
                    self._embed_and_store(texts_batch, chunk_batch)
                    chunks_total += len(chunk_batch)
                    chunk_batch, texts_batch = [], []
                if (i + 1) % 100 == 0:
                    logger.info(f"  Ilerleme: {i+1}/{len(files_to_index)}")
            except Exception as e:
                logger.debug(f"File processing failed: {e}")
                errors.append(f"{file_path}: {e}")
        if texts_batch:
            self._embed_and_store(texts_batch, chunk_batch)
            chunks_total += len(chunk_batch)
        return files_processed, chunks_total

    def _process_files_parallel(
        self,
        files_to_index: list[Path],
        batch_size: int,
        errors: List[str],
        num_workers: int = 4,
    ) -> Tuple[int, int]:
        """Process and embed files in parallel with multiprocessing."""
        from concurrent.futures import ProcessPoolExecutor, as_completed

        def _parse_file(file_path: Path) -> Tuple[List[Dict[str, Any]], Optional[str]]:
            """Parse a single file (for a separate process)."""
            try:
                from code_parser import CodeParser

                parser = CodeParser(
                    max_chunk_lines=self.cfg.chunk.max_chunk_lines,
                    min_chunk_lines=self.cfg.chunk.min_chunk_lines,
                )
                chunks = list(parser.parse_file(file_path))
                return chunks, None
            except Exception as e:
                return [], str(e)

        files_processed = 0
        chunks_total = 0
        chunk_batch: list[Dict[str, Any]] = []
        texts_batch: list[str] = []

        logger.info(f"  parallel indexing: {len(files_to_index)} files with {num_workers} workers")

        with ProcessPoolExecutor(max_workers=num_workers) as executor:
            futures = {executor.submit(_parse_file, Path(fp)): fp for fp in files_to_index}

            for i, future in enumerate(as_completed(futures)):
                file_path = futures[future]
                try:
                    chunks, err = future.result()
                    if err:
                        errors.append(f"{file_path}: {err}")
                        continue
                    chunk_batch.extend(chunks)
                    texts_batch.extend(ch["text"] for ch in chunks)
                    files_processed += 1

                    if len(texts_batch) >= batch_size:
                        self._embed_and_store(texts_batch, chunk_batch)
                        chunks_total += len(chunk_batch)
                        chunk_batch, texts_batch = [], []

                    if (i + 1) % 100 == 0:
                        logger.info(f"  Ilerleme: {i+1}/{len(files_to_index)}")

                except Exception as e:
                    errors.append(f"{file_path}: {e}")

        # Kalmis batch'leri isle
        if texts_batch:
            self._embed_and_store(texts_batch, chunk_batch)
            chunks_total += len(chunk_batch)

        return files_processed, chunks_total

    def _embed_and_store(self, texts: List[str], metadatas: List[Dict[str, Any]]) -> None:
        # BM25 vector katmanindan independent: her zaman doldurulur (LLM'siz mod da calisir).
        self.bm25.add(metadatas)
        try:
            vectors = self.embedder.encode_code(texts)
            self.store.add(vectors, metadatas)
        except (RuntimeError, ImportError) as e:
            # GPU / LLM_DISABLED / model / paket error (orn. ST 3.14 circular import):
            # vector yari closed, BM25-only devam. Beklenen state; her batch'te
            # tekrarlanir -> debug (A4 ruhu).
            logger.debug(f"Vector katmani closed (BM25-only devam): {e}")

    def _load_hash_cache(self) -> Dict[str, str]:
        try:
            with open(self.HASH_CACHE_PATH) as f:
                return json.load(f)  # type: ignore[no-any-return]
        except Exception as e:
            logger.debug(f"Hash cache load failed: {e}")
            return {}

    def _save_hash_cache(self, cache: Dict[str, str]) -> None:
        Path(self.HASH_CACHE_PATH).parent.mkdir(parents=True, exist_ok=True)
        if filelock:
            lock_path = self.HASH_CACHE_PATH + ".lock"
            with filelock.FileLock(lock_path, timeout=30):
                with open(self.HASH_CACHE_PATH, "w") as f:
                    json.dump(cache, f, indent=2)
        else:
            with open(self.HASH_CACHE_PATH, "w") as f:
                json.dump(cache, f, indent=2)

    def _walk_files(self, root: Path, glob_pattern: Optional[str] = None) -> Iterator[Path]:
        exclude = set(self.cfg.chunk.exclude_dirs)
        if glob_pattern:
            yield from root.rglob(glob_pattern)
            return
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            if set(path.relative_to(root).parts) & exclude:
                continue
            if path.suffix.lower() in self.cfg.chunk.extensions:
                yield path

    def stats(self) -> Dict[str, Any]:
        """Return index statistics."""
        return {
            "total_chunks": self.store.count,
            "bm25_docs": self.bm25.doc_count,
            "vector_dim": self.embedder.dim,
            "index_type": self.cfg.index.index_type,
        }

    def profile_memory(self) -> Dict[str, Any]:
        """Memory consumption profiling (GB)."""
        import os
        import tracemalloc

        result: Dict[str, Any] = {
            "process_rss_mb": 0,
            "python_tracked_mb": 0,
            "cuda_free_gb": None,
            "cuda_total_gb": None,
        }
        # Process RSS
        try:
            import subprocess

            r = subprocess.run(
                ["ps", "-o", "rss=", "-p", str(os.getpid())],
                capture_output=True,
                text=True,
                timeout=5,
            )
            rss = r.stdout.strip()
            if rss:
                result["process_rss_mb"] = round(int(rss) / 1024, 1)
        except Exception as e:
            logger.debug(f"Memory profiling failed: {e}", exc_info=True)

        # Python tracemalloc
        if tracemalloc.is_tracing():
            current, peak = tracemalloc.get_traced_memory()
            result["python_tracked_mb"] = round(current / 1024 / 1024, 1)
            result["python_peak_mb"] = round(peak / 1024 / 1024, 1)

        # CUDA memory
        try:
            import torch

            if torch.cuda.is_available():
                free, total = torch.cuda.mem_get_info()
                result["cuda_free_gb"] = round(free / 1024**3, 2)
                result["cuda_total_gb"] = round(total / 1024**3, 2)
                result["cuda_used_gb"] = round((total - free) / 1024**3, 2)
        except Exception as e:
            logger.debug(f"Memory profiling failed: {e}", exc_info=True)

        return result

    def refresh(self) -> None:
        """Reload index from disk and rebuild BM25."""
        """Diskten tekrar yukle ve BM25'i again create."""
        self.store.load()
        if self.store.count > 0:
            import json

            self.bm25 = BM25Index()
            try:
                with open(self.cfg.index.metadata_path) as f:
                    self.bm25.index(json.load(f))
            except Exception as e:
                logger.warning(f"BM25 refresh: {e}")

    def close(self) -> None:
        """Release resources and unload embedder."""
        self.embedder.unload()
