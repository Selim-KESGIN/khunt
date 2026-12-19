import argparse

from config import get_config
from output_formatter import OutputFormatter
from rag_engine import RAGEngine


def cmd_status(args: argparse.Namespace) -> int:
    """Sistem durumunu gosterir."""
    fmt = OutputFormatter()
    cfg = get_config()
    engine = RAGEngine()
    try:
        has_index = engine.load_index()
        bm25_count = engine.retriever.bm25.doc_count if has_index else 0
        fmt.print_status(
            cfg,
            has_index,
            engine.indexer.store.count if has_index else 0,
            engine.llm.is_available,
            bm25_count,
        )
        return 0
    finally:
        engine.close()
