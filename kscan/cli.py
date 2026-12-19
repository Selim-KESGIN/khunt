#!/usr/bin/env python3
"""Code-RAG Pro — CLI (ince dispatcher).

All commands are split into modules under the `cli/commands/` package.

Author: Selim Keskin
"""

import sys

from cli.cli_main import build_parser
from cli.commands import COMMAND_HANDLERS


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    handler = COMMAND_HANDLERS.get(args.command)
    if handler:
        return handler(args)

    from output_formatter import OutputFormatter

    OutputFormatter().print_error(f"Unknown komut: {args.command}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
