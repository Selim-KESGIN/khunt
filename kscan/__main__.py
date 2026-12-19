#!/usr/bin/env python3
"""
Code-RAG Pro — Unified CLI Entry Point.

Usage:
  code-rag index <path>            Kod tabanini indexle
  code-rag search <query>          Kod ara
  code-rag ask <question>          RAG (ara + LLM)
  code-rag xref <cmd> <target>     Cross-reference
  code-rag graph <cmd> <target>    Dependency grafi
  code-rag insights <cmd>          Code analysis
  code-rag review <target>         Kod inceleme
  code-rag impact <func>           Impact analysis
  code-rag bugs                    Bug scan
  code-rag patterns                Desen tespiti
  code-rag dashboard               Health dashboard
  code-rag refactor <target>       Refactoring suggestions
  code-rag testgen <target>        Test uretimi
  code-rag arch <cmd>              Architecture analysis
  code-rag brief                   Gunluk brifing
  code-rag report                  Kapsamli report
  code-rag server                  API sunucusunu baslat
  code-rag repl                    Interaktif shell
  code-rag status                  Sistem state
  code-rag stats                   Index istatistikleri
  code-rag history                 Query history
  code-rag like <file>             Feedback

Author: Selim Keskin
"""

from cli import main as cli_main


def main() -> None:
    """Unified entry point — delegates to cli.py."""
    try:
        cli_main()
    except Exception as e:
        import logging

        logging.error(f"An error occurred: {e}", exc_info=True)


if __name__ == "__main__":
    main()
