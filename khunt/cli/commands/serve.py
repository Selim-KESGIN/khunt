"""serve — API server command."""

import argparse

import uvicorn

from output_formatter import OutputFormatter


def cmd_serve(args: "argparse.Namespace") -> int:
    """FastAPI REST API sunucusunu baslat."""

    fmt = OutputFormatter()
    try:

        fmt.print_info(f"🌐 API sunucusu baslatiliyor: http://{args.host}:{args.port}")
        fmt.print_info("   Web UI: http://{args.host}:{args.port}/web/")
        uvicorn.run("server:app", host=args.host, port=args.port, reload=args.reload)
        return 0
    except ImportError:
        fmt.print_error("uvicorn is not installed. pip install uvicorn")
        return 1
    except KeyboardInterrupt:
        fmt.print_info("Sunucu durduruldu.")
        return 0
