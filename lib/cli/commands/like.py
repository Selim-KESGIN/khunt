"""like — Feedback recording command."""

import argparse

from output_formatter import OutputFormatter
from ranker import SmartRanker


def cmd_like(args: "argparse.Namespace") -> int:
    """Geri bildirim."""

    fmt = OutputFormatter()

    ranker = SmartRanker()
    ranker.load_feedback()
    ranker.record_feedback(
        {
            "file": args.file,
            "start_line": args.line,
            "language": "",
            "chunk_type": "",
            "text": "",
        },
        useful=not args.not_useful,
    )
    label = "faydali" if not args.not_useful else "faydasiz"
    fmt.print_success(
        f"Isaretlendi: {args.file} ({label}) — {ranker._total_feedback} toplam"
    )
    return 0
