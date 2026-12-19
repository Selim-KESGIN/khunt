import argparse
from typing import Any

from output_formatter import OutputFormatter
from rag_engine import RAGEngine

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # search
    p = subparsers.add_parser("search", help="Kod ara")
    p.add_argument("query", help="Arama sorgusu")
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--method", choices=["hybrid", "vector", "bm25"], default="hybrid")
    p.add_argument("--language", default=None)

    # ask
    p = subparsers.add_parser("ask", help="RAG soru-cevap")
    p.add_argument("query", help="Soru")
    p.add_argument("--top-k", type=int, default=8)
    p.add_argument("--language", default=None)
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--method", choices=["hybrid", "vector", "bm25"], default="hybrid")

    # files (E5: dogal dilde dosya siralamasi)
    p = subparsers.add_parser(
        "files",
        help="Dogal dilde dosya siralamasi (BGE-M3; 'bu soruyla ilgili dosyalar?')",
    )
    p.add_argument("soru", help="Dogal dil sorgusu (orn. 'retry mantigi nerede?')")
    p.add_argument("--top", type=int, default=10, help="Donuscek dosya sayisi")
    p.add_argument(
        "--min",
        dest="min_score",
        type=float,
        default=0.0,
        help="Skor alt siniri (0.4+ = guclu)",
    )
    p.add_argument(
        "--meta",
        default=None,
        help="Metadata yolu (varsayilan: ./data/code_metadata.json)",
    )
    p.add_argument("--json", action="store_true", help="JSON cikti")

    # index
    p = subparsers.add_parser("index", help="Kod dizinini olustur")
    p.add_argument("path", help="Proje dizini")
    p.add_argument("--glob", default="**/*.py")
    p.add_argument("--batch-size", type=int, default=64)
    p.add_argument("--incremental", action="store_true")

    # stats
    subparsers.add_parser("stats", help="Dizin istatistikleri")

    # status
    subparsers.add_parser("status", help="Sistem durumu")

    # history
    p = subparsers.add_parser("history", help="Sorgu gecmisi")
    p.add_argument("--clear", action="store_true")
    p.add_argument("--replay", type=int, default=None)
    p.add_argument("--limit", type=int, default=20)


def cmd_search(args: argparse.Namespace) -> int:
    """Kod tabaninda hibrit arama yapar."""
    fmt = OutputFormatter()
    engine = RAGEngine()
    try:
        if not engine.load_index():
            fmt.print_error("Index bulunamadi! python cli.py index /path/to/project")
            return 1
        results, method, elapsed = engine.search(
            args.query, top_k=args.top_k, method=args.method, language=args.language
        )
        fmt.print_search_results(results, args.query, method, elapsed)
        return 0
    finally:
        engine.close()
