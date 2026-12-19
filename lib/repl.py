#!/usr/bin/env python3
"""Code-RAG Pro — Interaktif REPL (Read-Eval-Print Loop).

Terminal uzerinden RAG sorgulari yapmaniza olanak tanir.
Kullanici girdisi prompt injection'a karsi korunmustur.

Kullanım:
    python cli.py repl
    veya:
    python repl.py

Komutlar:
    <sorgu>              Arama yapar (BM25 + Vector)
    ask <soru>           RAG: ara + LLM yanit
    stats                Index istatistikleri
    history              Sorgu gecmisi
    help                 Komut listesi
    quit / exit / Ctrl+D Cikis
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
    "Komutlar: ask <soru>, stats, history, help, quit\n"
    "───────────────────────────────────────────\n"
)


def _safe_query(query: str) -> str:
    """Kullanici sorgusunu prompt injection'a karsi kontrol eder."""
    try:
        return sanitize_user_input(query)
    except PromptInjectionError:
        fmt.print_error("Güvenlik: Sorgu reddedildi (prompt injection tespit edildi)")
        return ""


def _do_search(query: str, engine: RAGEngine) -> None:
    """Arama yapar."""
    safe_q = _safe_query(query)
    if not safe_q:
        return
    results, method, elapsed = engine.search(safe_q, top_k=10, method="hybrid")
    fmt.print_search_results(results, safe_q, method, elapsed)
    HISTORY.append(f"search: {query}")


def _do_ask(query: str, engine: RAGEngine) -> None:
    """RAG soru-cevap yapar."""
    safe_q = _safe_query(query)
    if not safe_q:
        return
    answer = engine.ask(safe_q, top_k=8, use_llm=True)
    from rich.console import Console
    from rich.markdown import Markdown

    Console().print(Markdown(answer))
    HISTORY.append(f"ask: {query}")


def _do_stats(engine: RAGEngine) -> None:
    """Index istatistiklerini gosterir."""
    stats = engine.stats()
    fmt.print_index_stats(stats)


def _do_history() -> None:
    """Sorgu gecmisini gosterir."""
    if not HISTORY:
        fmt.print_info("Sorgu gecmisi bos.")
        return
    for i, entry in enumerate(HISTORY, 1):
        fmt.print_info(f"  {i}. {entry}")


def _do_help() -> None:
    """Yardim mesajini gosterir."""
    fmt.print_info("""
Komutlar:
  <sorgu>            Kod arar (BM25 + Vector hibrit arama)
  ask <soru>         RAG: ara + LLM ile yanit
  stats              Index istatistikleri
  history            Sorgu gecmisi
  help               Bu mesaj
  quit / exit        Cikis
""")


def main() -> int:
    """REPL ana dongusu."""
    get_config()
    engine = RAGEngine()

    try:
        if not engine.load_index():
            fmt.print_error(
                "Index bulunamadi! Once 'python cli.py index /path' calistirin."
            )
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
