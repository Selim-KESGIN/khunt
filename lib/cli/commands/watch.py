"""watch — File watcher command."""

import argparse
import sys as _sys

from output_formatter import OutputFormatter
from watch import main as watch_main


def cmd_watch(args: "argparse.Namespace") -> int:
    """Dosya degisikliklerini izleyip otomatik re-index yapar."""

    fmt = OutputFormatter()
    try:

        fmt.print_info(f"👁️ Dosya izleyici baslatiliyor: {args.path or '.'}")
        _sys.argv = ["watch.py", args.path or "."]
        watch_main()
        return 0
    except ImportError as e:
        fmt.print_error(f"watchdog yuklu degil: {e}")
        return 1
    except KeyboardInterrupt:
        return 0
