"""cfg — Control flow graph analysis command."""

import argparse

from exceptions import validate_path
from output_formatter import OutputFormatter


def cmd_cfg(args: "argparse.Namespace") -> int:
    """Control Flow Graph analizi yapar."""
    fmt = OutputFormatter()
    try:
        from cfg_analyzer import CFGAnalyzer

        analyzer = CFGAnalyzer()
        source = (
            validate_path(args.file).read_text(encoding="utf-8")
            if args.file
            else args.code
        )
        if not source:
            fmt.print_error("Kod belirtilmedi (--file veya --code).")
            return 1

        cfg = analyzer.build(source)
        cc = analyzer.complexity()

        if args.json:
            import json as _json

            print(
                _json.dumps(
                    {
                        "blocks": len(cfg.blocks),
                        "edges": len(cfg.edges),
                        "complexity": cc,
                        "entry": cfg.entry_id,
                        "exit": cfg.exit_id,
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
        else:
            fmt.console.print("\n[bold]🔀 CFG Analizi[/bold]")
            fmt.console.print(f"  Basic blocks: {len(cfg.blocks)}")
            fmt.console.print(f"  Edges: {len(cfg.edges)}")
            fmt.console.print(f"  Cyclomatic complexity (McCabe): {cc}")
            fmt.console.print(f"  Entry: B{cfg.entry_id} | Exit: B{cfg.exit_id}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
