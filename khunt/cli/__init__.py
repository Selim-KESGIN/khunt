"""Code-RAG Pro — CLI package module.

Commands are split into modules under the `cli.commands` subpackage.

Author: Selim Keskin
"""

from typing import Any, List, Optional

try:
    from importlib.metadata import version as _version

    __version__ = _version("khunt")
except Exception:
    __version__ = "0.1.0"

# Lazy imports — to avoid top-level import cost
# Functions are only loaded when called


def create_parser() -> Any:
    from cli.cli_main import build_parser

    return build_parser()


def execute_command(args: Any) -> int:
    from cli.commands import COMMAND_HANDLERS

    handler = COMMAND_HANDLERS.get(args.command)
    if handler:
        return handler(args)
    from output_formatter import OutputFormatter

    OutputFormatter().print_error(f"Unknown komut: {args.command}")
    return 1


def main(argv: Optional[List[str]] = None) -> int:
    from cli.cli_main import main as _main

    return _main(argv)
