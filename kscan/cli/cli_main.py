#!/usr/bin/env python3
"""Code-RAG Pro — CLI Main Input Noktasi (dispatcher).

All commands are loaded from here. Each command group lives in its own module
defined here; registered via register_subparsers().

Author: Selim Keskin
"""

import argparse
import sys
from typing import List, Optional

from cli.commands import COMMAND_HANDLERS
from cli.commands.analysis import register_subparsers as _reg_analysis
from cli.commands.config import register_subparsers as _reg_config
from cli.commands.git import register_subparsers as _reg_git
from cli.commands.prediction import register_subparsers as _reg_prediction

# -- komut modules --
from cli.commands.search import register_subparsers as _reg_search
from cli.commands.server import register_subparsers as _reg_server
from cli.commands.special import register_subparsers as _reg_special
from cli.commands.tools import register_subparsers as _reg_tools
from output_formatter import OutputFormatter

# -- tum register functions --
_REGISTRARS = [
    _reg_search,
    _reg_config,
    _reg_server,
    _reg_git,
    _reg_prediction,
    _reg_special,
    _reg_analysis,
    _reg_tools,
]

# -- command -> module function map --
# (handler functions cli.commands/__init__.py'den loads)

# ---------------------------------------------------------------------------
# Parser olusturma
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="coderag",
        description="Code-RAG Pro (kscan) — smart code analysis & RAG system",
    )
    parser.add_argument("--profile", default=None, help="Project profile")
    parser.add_argument("--config", default=None, help="Config file (env KEY=VALUE format)")
    parser.add_argument("--verbose", "-v", action="store_true")
    parser.add_argument("--quiet", "-q", action="store_true")
    try:
        from cli import __version__ as _kscan_version
    except Exception:
        _kscan_version = "2.0.0"
    parser.add_argument(
        "--version",
        action="version",
        version=f"kscan {_kscan_version}",
    )

    subparsers = parser.add_subparsers(dest="command")

    # Her modul kendi subparser'larini kaydeder
    for reg in _REGISTRARS:
        reg(subparsers)

    return parser


# ---------------------------------------------------------------------------
# CLI input
# ---------------------------------------------------------------------------


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if getattr(args, "config", None):
        from dotenv import load_dotenv

        load_dotenv(args.config)

    if not args.command:
        parser.print_help()
        return 0

    # Handler dispatch
    handler = COMMAND_HANDLERS.get(args.command)
    if handler:
        return handler(args)

    fmt = OutputFormatter()
    fmt.print_error(f"Unknown komut: {args.command}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
