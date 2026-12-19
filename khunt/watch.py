#!/usr/bin/env python3
"""
File Watcher — watch code changes and reindex automatically.
Requires the watchdog library (optional dependency).

Usage:
  python watch.py /path/to/project        # watch and auto-index
  python watch.py /path/to/project --debounce 5  # 5 s debounce

Author: Selim Keskin
"""

import logging
import time
from pathlib import Path
from typing import Any, Set

try:
    from watchdog.events import FileSystemEvent
except ImportError:  # watchdog is an optional dependency (watch command)
    FileSystemEvent = Any

from bm25_index import BM25Index
from code_parser import CodeParser
from config import get_config
from embedder import CodeEmbedder
from vector_store import VectorStore

logger = logging.getLogger("watch")


class CodeWatcher:
    """Dosya sistemi izleyici — degisen files otomatik reindex'ler.

    Hash tabanli degisiklik tespiti: her dosyanin SHA-256 hash'ini
    onceki with state karsilastirir. Only gercekten degisen files
    again indexlenir.
    """

    def __init__(self, root_dir: str, debounce_seconds: float = 3.0) -> None:
        self.root = Path(root_dir).resolve()
        self.debounce = debounce_seconds
        self.cfg = get_config()
        self.parser = CodeParser()
        self.embedder = CodeEmbedder()
        self.store = VectorStore()
        self.bm25 = BM25Index()

        self._hashes: dict[str, Any] = {}
        self._pending: Set[Path] = set()
        self._last_event = 0.0

    def start(self) -> None:
        """Izlemeye basla."""
        try:
            from watchdog.events import FileSystemEventHandler
            from watchdog.observers import Observer
        except ImportError:
            logger.error("watchdog is not installed. pip install watchdog")
            return

        # Mevcut index'i yukle
        if not self.store.load():
            logger.info("index not found, running first indexing pass...")
            self._full_index()
        else:
            # Mevcut hash'leri hesapla
            self._init_hashes()

        logger.info(f"Izleme basladi: {self.root}")
        logger.info("waiting for changes... (stop with Ctrl+C)")

        class Handler(FileSystemEventHandler):
            def __init__(self, watcher: CodeWatcher) -> None:
                self.w = watcher

            def on_modified(self, event: FileSystemEvent) -> None:
                if not event.is_directory:
                    self.w._on_change(Path(str(event.src_path)))

            def on_created(self, event: FileSystemEvent) -> None:
                if not event.is_directory:
                    self.w._on_change(Path(str(event.src_path)))

        observer = Observer()
        observer.schedule(Handler(self), str(self.root), recursive=True)
        observer.start()

        try:
            while True:
                time.sleep(1)
                self._process_pending()
        except KeyboardInterrupt:
            observer.stop()
            logger.info("Izleme durduruldu")
        observer.join()

    # ------------------------------------------------------------------

    def _on_change(self, path: Path) -> None:
        """Dosya degisikligi tespit edildi."""
        if path.suffix.lower() not in self.cfg.chunk.extensions:
            return
        self._pending.add(path)
        self._last_event = time.time()

    def _process_pending(self) -> None:
        """Debounce: son olaydan N saniye sonra toplu indexle."""
        if not self._pending:
            return
        if time.time() - self._last_event < self.debounce:
            return

        files = list(self._pending)
        self._pending.clear()

        # Hash kontrolu: gercekten degismis mi?
        changed = []
        for fp in files:
            try:
                h = self.parser.compute_file_hash(fp)
            except Exception as e:
                logger.debug(f"File hash computation failed: {e}")
                continue
            old = self._hashes.get(str(fp), "")
            if h != old:
                changed.append(fp)
                self._hashes[str(fp)] = h

        if not changed:
            return

        logger.info(f"Reindex: {len(changed)} degisen file")
        chunks_total = 0
        for fp in changed:
            try:
                for ch in self.parser.parse_file(fp):
                    vec = self.embedder.encode_code([ch["text"]])
                    self.store.add(vec, [ch])
                    self.bm25.add([ch])
                    chunks_total += 1
            except Exception as e:
                logger.warning(f"Reindex error: {fp} — {e}")

        self.store.save()
        logger.info(f"Reindex complete: {chunks_total} chunk, {self.store.count} toplam")

    def _full_index(self) -> None:
        """Ilk tam indexleme."""
        from indexer import CodeIndexer

        idx = CodeIndexer()
        idx.index(str(self.root))
        idx.close()
        self.store.load()
        self._init_hashes()

    def _init_hashes(self) -> None:
        """Mevcut dosyalarin hash'lerini hesapla."""
        count = 0
        for fp in self.root.rglob("*"):
            if not fp.is_file():
                continue
            if fp.suffix.lower() in self.cfg.chunk.extensions:
                try:
                    self._hashes[str(fp)] = self.parser.compute_file_hash(fp)
                    count += 1
                except Exception as e:
                    logger.warning(f"Dosya hash hesaplama error ({fp}): {e}")
        logger.info(f"Hash cache: {count} file")


def main() -> None:
    import argparse

    p = argparse.ArgumentParser(description="Code-RAG File Watcher")
    p.add_argument("path", nargs="?", default=".", help="Directory to watch")
    p.add_argument("--debounce", type=float, default=3.0, help="Debounce time (seconds)")
    p.add_argument("-v", "--verbose", action="store_true")
    args = p.parse_args()

    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )

    w = CodeWatcher(args.path, debounce_seconds=args.debounce)
    w.start()


if __name__ == "__main__":
    main()
