import argparse
from typing import Any

from output_formatter import OutputFormatter
from rag_engine import RAGEngine

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # search
    p = subparsers.add_parser("search", help="Search code")
    p.add_argument("query", help="Search query")
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--method", choices=["hybrid", "vector", "bm25"], default="hybrid")
    p.add_argument("--language", default=None)

    # ask
    p = subparsers.add_parser("ask", help="RAG question answering")
    p.add_argument("query", help="Question")
    p.add_argument("--top-k", type=int, default=8)
    p.add_argument("--language", default=None)
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--method", choices=["hybrid", "vector", "bm25"], default="hybrid")

    # files (E5: in natural language file ranking)
    p = subparsers.add_parser(
        "files",
        help="Natural-language file ranking (BGE-M3; e.g. 'which files relate to this?')",
    )
    p.add_argument("question", help="Natural-language query (e.g. 'where is the retry logic?')")
    p.add_argument("--top", type=int, default=10, help="Number of files to return")
    p.add_argument(
        "--min",
        dest="min_score",
        type=float,
        default=0.0,
        help="Score lower bound (0.4+ = strong)",
    )
    p.add_argument(
        "--meta",
        default=None,
        help="Metadata path (default: ./data/code_metadata.json)",
    )
    p.add_argument("--json", action="store_true", help="JSON output")

    # index
    p = subparsers.add_parser("index", help="Build the code index")
    p.add_argument("path", help="Project directory")
    p.add_argument("--glob", default="**/*.py")
    p.add_argument("--batch-size", type=int, default=64)
    p.add_argument("--incremental", action="store_true")

    # stats
    subparsers.add_parser("stats", help="Index statistics")

    # status
    subparsers.add_parser("status", help="System status")

    # history
    p = subparsers.add_parser("history", help="Query history")
    p.add_argument("--clear", action="store_true")
    p.add_argument("--replay", type=int, default=None)
    p.add_argument("--limit", type=int, default=20)


def cmd_search(args: argparse.Namespace) -> int:
    """Kod tabaninda hibrit search yapar."""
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
