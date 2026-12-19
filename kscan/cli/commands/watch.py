"""watch — File watcher command."""

import argparse
import sys as _sys

from output_formatter import OutputFormatter
from watch import main as watch_main


def cmd_watch(args: "argparse.Namespace") -> int:
    """Dosya degisikliklerini izleyip otomatik re-index yapar."""

    fmt = OutputFormatter()
    # Safety gate (19 Ara release review): watch re-indexes into the ACTIVE
    # data/ index and silently overwrites it — require confirmation.
    from pathlib import Path

    if Path("data/code_metadata.json").exists() and not getattr(args, "yes", False):
        fmt.print_warning("watch re-indexes into the current data/ index and overwrites it.")
        if _sys.stdin.isatty():
            if input("Overwrite existing index? [y/N] ").strip().lower() not in (
                "y",
                "yes",
            ):
                fmt.print_info("Aborted.")
                return 0
        else:
            fmt.print_error("Non-interactive: pass --yes to confirm the overwrite.")
            return 2
    try:

        fmt.print_info(f"👁️ Dosya izleyici baslatiliyor: {args.path or '.'}")
        _sys.argv = ["watch.py", args.path or "."]
        watch_main()
        return 0
    except ImportError as e:
        fmt.print_error(f"watchdog is not installed: {e}")
        return 1
    except KeyboardInterrupt:
        return 0
