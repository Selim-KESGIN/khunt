"""selfperfect — AI self-healing command."""

import argparse

from output_formatter import OutputFormatter
from self_perfect import main as selfperfect_main


def cmd_selfperfect(args: "argparse.Namespace") -> int:
    """AI destekli kendi kendini iyilestirme dongusu."""

    fmt = OutputFormatter()
    # Safety gate: this loop REWRITES target files in place (19 Ara release
    # review) — an explicit --apply is required to proceed.
    if not getattr(args, "apply", False):
        fmt.print_error("self-perfect rewrites the target files in place. " "Re-run with --apply to proceed.")
        return 2
    try:

        fmt.print_info("🚀 AI Self-Healing Loop baslatiliyor...")
        selfperfect_main()
        return 0
    except ImportError as e:
        fmt.print_error(f"self_perfect module could not be loaded: {e}")
        return 1
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 0
    except Exception as e:
        fmt.print_error(f"Self-perfect error: {e}")
        return 1
