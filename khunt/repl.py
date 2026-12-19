#!/usr/bin/env python3
"""Code-RAG Pro — Interaktif REPL (Read-Eval-Print Loop).

Terminal uzerinden RAG queries yapmaniza olanak tanir.
Kullanici input prompt injection'a karsi korunmustur.

Usage:
    python cli.py repl
    or:
    python repl.py

Komutlar:
    <query>              Search yapar (BM25 + Vector)
    ask <question>           RAG: ara + LLM answer
    stats                Index istatistikleri
    history              Query history
    help                 Komut listesi
    quit / exit / Ctrl+D Cikis

Author: Selim Keskin
"""

import sys
from typing import List

from config import get_config
from exceptions import PromptInjectionError
from output_formatter import OutputFormatter

# Prompt injection korumasi
from prompt_engine import sanitize_user_input
from rag_engine import RAGEngine

fmt = OutputFormatter()
HISTORY: List[str] = []

BANNER = (
    "\n"
    "╔══════════════════════════════════════════╗\n"
    "║     Code-RAG Pro — Interaktif REPL      ║\n"
    "╚══════════════════════════════════════════╝\n"
    "\n"
    "Komutlar: ask <question>, stats, history, help, quit\n"
    "───────────────────────────────────────────\n"
)


def _safe_query(query: str) -> str:
    """Checks a user query against prompt injection."""
    try:
        return sanitize_user_input(query)
    except PromptInjectionError:
        fmt.print_error("security: query rejected (prompt injection detected)")
        return ""


def _do_search(query: str, engine: RAGEngine) -> None:
    """Search yapar."""
    safe_q = _safe_query(query)
    if not safe_q:
        return
    results, method, elapsed = engine.search(safe_q, top_k=10, method="hybrid")
    fmt.print_search_results(results, safe_q, method, elapsed)
    HISTORY.append(f"search: {query}")


def _do_ask(query: str, engine: RAGEngine) -> None:
    """RAG question-answer yapar."""
    safe_q = _safe_query(query)
    if not safe_q:
        return
    answer = engine.ask(safe_q, top_k=8, use_llm=True)
    from rich.console import Console
    from rich.markdown import Markdown

    Console().print(Markdown(answer))
    HISTORY.append(f"ask: {query}")


def _do_stats(engine: RAGEngine) -> None:
    """Index istatistiklerini shows."""
    stats = engine.stats()
    fmt.print_index_stats(stats)


def _do_history() -> None:
    """Query historyni shows."""
    if not HISTORY:
        fmt.print_info("Query history empty.")
        return
    for i, entry in enumerate(HISTORY, 1):
        fmt.print_info(f"  {i}. {entry}")


def _do_help() -> None:
    """Yardim mesajini shows."""
    fmt.print_info("""
Komutlar:
  <query>            Kod searches (BM25 + Vector hibrit search)
  ask <question>         RAG: search + answer with the LLM
  stats              Index istatistikleri
  history            Query history
  help               Bu mesaj
  quit / exit        Cikis
""")


def main() -> int:
    """REPL main dongusu."""
    get_config()
    engine = RAGEngine()

    try:
        if not engine.load_index():
            fmt.print_error("Index bulunamadi! Once 'python cli.py index /path' run.")
            return 1

        print(BANNER)

        while True:
            try:
                line = input("code-rag> ").strip()
            except (EOFError, KeyboardInterrupt):
                break

            if not line:
                continue

            if line.lower() in ("quit", "exit", "q"):
                break
            elif line.lower() == "help":
                _do_help()
            elif line.lower() == "stats":
                _do_stats(engine)
            elif line.lower() == "history":
                _do_history()
            elif line.startswith("ask "):
                _do_ask(line[4:].strip(), engine)
            else:
                _do_search(line, engine)

    finally:
        engine.close()

    print("\nGoruluse kadar!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
