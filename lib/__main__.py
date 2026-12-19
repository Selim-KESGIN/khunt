#!/usr/bin/env python3
"""
Code-RAG Pro — Unified CLI Entry Point.

Kullanim:
  code-rag index <path>            Kod tabanini indexle
  code-rag search <query>          Kod ara
  code-rag ask <question>          RAG (ara + LLM)
  code-rag xref <cmd> <target>     Cross-reference
  code-rag graph <cmd> <target>    Bagimlilik grafi
  code-rag insights <cmd>          Kod analizi
  code-rag review <target>         Kod inceleme
  code-rag impact <func>           Etki analizi
  code-rag bugs                    Bug taramasi
  code-rag patterns                Desen tespiti
  code-rag dashboard               Saglik paneli
  code-rag refactor <target>       Refactoring onerileri
  code-rag testgen <target>        Test uretimi
  code-rag arch <cmd>              Mimari analizi
  code-rag brief                   Gunluk brifing
  code-rag report                  Kapsamli rapor
  code-rag server                  API sunucusunu baslat
  code-rag repl                    Interaktif shell
  code-rag status                  Sistem durumu
  code-rag stats                   Index istatistikleri
  code-rag history                 Sorgu gecmisi
  code-rag like <file>             Geri bildirim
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
