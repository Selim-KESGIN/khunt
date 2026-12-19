"""dataflow — Data flow and taint analysis command."""

import argparse

from exceptions import validate_path
from output_formatter import OutputFormatter


def cmd_dataflow(args: "argparse.Namespace") -> int:
    """Data flow ve taint analysis yapar."""
    fmt = OutputFormatter()
    try:
        from dataflow import DataFlowAnalyzer

        analyzer = DataFlowAnalyzer()
        source = validate_path(args.file).read_text(encoding="utf-8") if args.file else args.code
        if not source:
            fmt.print_error("no code given (--file or --code).")
            return 1

        analyzer.analyze(source)
        taint_flows = analyzer.find_taint_flows()
        unused = analyzer.find_unused_vars()
        ubd = analyzer.find_use_before_def()

        if args.json:
            import json as _json

            print(
                _json.dumps(
                    {
                        "taint_flows": taint_flows,
                        "unused_vars": unused,
                        "use_before_def": ubd,
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
        else:
            fmt.console.print("\n[bold]📊 Data flow Analysis[/bold]")
            fmt.console.print(f"  Taint flow'lar: {len(taint_flows)}")
            fmt.console.print(f"  Kullanilmayan variables: {len(unused)}")
            fmt.console.print(f"  Use-before-def: {len(ubd)}")
            if taint_flows:
                fmt.console.print("\n[bold]⚠️ Taint Flow'lar:[/bold]")
                for tf in taint_flows[:10]:
                    icon = "✅" if tf.get("sanitized") else "🔴"
                    fmt.console.print(f"  {icon} {tf.get('source', '?')} → {tf.get('sink', '?')}")
            if ubd:
                fmt.console.print("\n[bold]⚠️ Use-before-def:[/bold]")
                for u in ubd[:10]:
                    fmt.console.print(f"  🔴 {u.get('name', '?')} (line {u.get('line', '?')})")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1
