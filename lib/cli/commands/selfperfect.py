"""selfperfect — AI self-healing command."""

import argparse

from output_formatter import OutputFormatter
from self_perfect import main as selfperfect_main


def cmd_selfperfect(args: "argparse.Namespace") -> int:
    """AI destekli kendi kendini iyilestirme dongusu."""

    fmt = OutputFormatter()
    try:

        fmt.print_info("🚀 AI Self-Healing Loop baslatiliyor...")
        selfperfect_main()
        return 0
    except ImportError as e:
        fmt.print_error(f"self_perfect modulu yuklenemedi: {e}")
        return 1
    except SystemExit as e:
        return e.code if isinstance(e.code, int) else 0
    except Exception as e:
        fmt.print_error(f"Self-perfect hatasi: {e}")
        return 1
