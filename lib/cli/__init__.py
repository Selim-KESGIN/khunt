"""Code-RAG Pro — CLI Paket Modulu.

Komutlar `cli.commands` alt paketinde modullere ayrilmistir.
"""

from typing import Any, List, Optional

__version__ = "2.0.0"

# Lazy imports — cikarsal importu onlemek icin
# Fonksiyonlar sadece cagrildiginda yuklenir


def create_parser() -> Any:
    from cli.cli_main import build_parser

    return build_parser()


def execute_command(args: Any) -> int:
    from cli.commands import COMMAND_HANDLERS

    handler = COMMAND_HANDLERS.get(args.command)
    if handler:
        return handler(args)
    from output_formatter import OutputFormatter

    OutputFormatter().print_error(f"Bilinmeyen komut: {args.command}")
    return 1


def main(argv: Optional[List[str]] = None) -> int:
    from cli.cli_main import main as _main

    return _main(argv)
