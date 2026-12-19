"""Code-RAG Pro — Sunucu komutlari (serve, watch)."""

import argparse
import sys as _sys
from typing import Any

from output_formatter import OutputFormatter
from watch import main as watch_main

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # serve
    p = subparsers.add_parser("serve", help="Start the REST API")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8001)
    p.add_argument("--reload", action="store_true")
    p.add_argument("--reindex", action="store_true")

    # watch
    p = subparsers.add_parser("watch", help="File watcher + automatic re-index")
    p.add_argument("path", nargs="?", default=".")
    p.add_argument(
        "--yes",
        "-y",
        action="store_true",
        help="Skip the overwrite confirmation when an existing index is present",
    )


# ---------------------------------------------------------------------------
# Komut functions
# ---------------------------------------------------------------------------


def cmd_serve(args: argparse.Namespace) -> int:
    """REST API sunucusunu baslatir."""
    fmt = OutputFormatter()
    try:

        fmt.print_info(f"🚀 Server baslatiliyor: http://{args.host}:{args.port}")
        import uvicorn

        uvicorn.run("server:app", host=args.host, port=args.port, reload=args.reload)
        return 0
    except ImportError:
        fmt.print_error("uvicorn is not installed: pip install uvicorn")
        return 1
    except Exception as e:
        fmt.print_error(f"Server baslatilamadi: {e}")
        return 1


def cmd_watch(args: argparse.Namespace) -> int:
    """Dosya degisikliklerini izleyip otomatik re-index yapar."""
    fmt = OutputFormatter()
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
