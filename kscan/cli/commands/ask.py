import argparse

from rich.console import Console
from rich.markdown import Markdown

from output_formatter import OutputFormatter
from rag_engine import RAGEngine


def cmd_ask(args: argparse.Namespace) -> int:
    """RAG tabanli question-answer: search + LLM answer."""
    fmt = OutputFormatter()
    engine = RAGEngine()
    try:
        if not engine.load_index():
            fmt.print_error("Index bulunamadi! python cli.py index /path/to/project")
            return 1
        answer = engine.ask(
            args.query,
            top_k=args.top_k,
            language=args.language,
            use_llm=not args.no_llm,
            method=args.method,
        )

        Console().print(Markdown(answer))
        return 0
    finally:
        engine.close()
