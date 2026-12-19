import argparse

from output_formatter import OutputFormatter
from rag_engine import RAGEngine


def cmd_stats(args: argparse.Namespace) -> int:
    """Dizin istatistiklerini gosterir."""
    fmt = OutputFormatter()
    engine = RAGEngine()
    try:
        if not engine.load_index():
            fmt.print_warning("Index bulunamadi.")
            return 1
        s = engine.stats()
        fmt.print_success(
            f"Chunk: {s['total_chunks']} | BM25: {s['bm25_docs']} | "
            f"Boyut: {s['vector_dim']}d | Tip: {s['index_type']}"
        )
        return 0
    finally:
        engine.close()
