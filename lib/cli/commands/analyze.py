"""analyze — Cross-analyzer integrated analysis command."""

import argparse
from typing import Any

from analyzer_context import AnalyzerContext
from output_formatter import OutputFormatter


def cmd_analyze(args: "argparse.Namespace") -> int:
    """Cross-analyzer entegre analiz (Faz 2.1)."""

    fmt = OutputFormatter()

    ctx = AnalyzerContext()
    if not ctx.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    if args.target == "all":
        results = ctx.analyze_all(top_n=args.top_n)
        fmt.console.print(f"\n[bold]🔍 Cross-Analyzer Top {len(results)}[/bold]")
        for i, r in enumerate(results, 1):
            icon: Any = {"critical": "🔴", "high": "🟡", "medium": "🟠", "low": "🟢"}
            lvl = r["risk_level"]
            fmt.console.print(
                f"  [{i:2d}] {icon.get(lvl, '•')} [cyan]{r['function']}[/cyan] "
                f"(risk:{r['combined_risk']}) @ {r['file']}:{r['line']}"
            )
            if r.get("summary"):
                fmt.console.print(f"       [dim]{r['summary']}[/dim]")
    else:
        result = ctx.analyze(args.target)
        if "error" in result:
            fmt.print_error(result["error"])
            return 1
        fmt.console.print(f"\n[bold]🔍 Cross-Analyzer: {result['function']}()[/bold]")
        fmt.console.print(
            f"  Combined Risk: {result['combined_risk']} ({result['risk_level']})"
        )
        for name, data in result["analyzers"].items():
            icon = (
                "🟢" if data["score"] < 0.3 else "🟠" if data["score"] < 0.6 else "🔴"
            )
            fmt.console.print(f"    {icon} {name}: {data['score']}")
    return 0
