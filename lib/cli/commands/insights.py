"""insights — Code quality analysis commands."""

import argparse
from typing import Any

from output_formatter import OutputFormatter


def _risk_icon(risk: str) -> str:
    icons = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}
    return icons.get(risk, "⚪")


def _severity_icon(severity: str) -> str:
    icons = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}
    return icons.get(severity, "⚪")


def _insight_hotspots(fmt: OutputFormatter, ins: Any, args: Any) -> None:
    hs = ins.hotspots(args.top_n)
    fmt.console.print(f"\n[bold]🔥 Hotspots (risk={args.top_n})[/bold]\n")
    for i, h in enumerate(hs, 1):
        icon = _risk_icon(h["risk"])
        fmt.console.print(
            f"  [{i:2d}] {icon} [cyan]{h['function_name']}[/cyan]() "
            f"@ [dim]{h['file']}:{h['start_line']}[/dim]\n"
            f"      CC:{h['complexity']} | callers:{h['caller_count']} | "
            f"imports:{h['import_count']} | hotspot:{h['hotspot_score']}"
        )


def _insight_files(fmt: OutputFormatter, ins: Any, args: Any) -> None:
    fh = ins.file_hotspots(args.top_n)
    fmt.console.print("\n[bold]📁 File Hotspots[/bold]\n")
    for i, f in enumerate(fh, 1):
        fmt.console.print(
            f"  [{i:2d}] [yellow]{f['file']}[/yellow]\n"
            f"      funcs:{f['functions']} | CC:{f['total_complexity']} | "
            f"coupled:{f['coupled_files']} | lines:{f['total_lines']}"
        )


def _insight_summary(fmt: OutputFormatter, ins: Any, args: Any) -> None:
    s = ins.summary()
    fmt.console.print("\n[bold]📊 Proje Ozeti[/bold]\n")
    fmt.console.print(
        f"  Files: {s['files']} | Functions: {s['functions']} | Classes: {s['classes']}"
    )
    fmt.console.print(
        f"  Chunks: {s['chunks']} | Dependency edges: {s['dependency_edges']}"
    )
    fmt.console.print(
        f"  Avg complexity: {s['avg_complexity']} | Avg coupling: {s['avg_coupling']}"
    )
    fmt.console.print("\n  Complexity Distribution:")
    for label, count in s["complexity_distribution"].items():
        fmt.console.print(f"    {label}: {count}")
    fmt.console.print(
        f"\n  Top Imports: {', '.join(f'{m}({c})' for m, c in s['top_imports'][:8])}"
    )


def _insight_risks(fmt: OutputFormatter, ins: Any, args: Any) -> None:
    risks = ins.risk_assessment()
    if risks:
        fmt.console.print(f"\n[bold]⚠️  Risk Assessment ({len(risks)} items)[/bold]\n")
        for r in risks:
            sev = _severity_icon(r["severity"])
            fmt.console.print(f"  {sev} [{r['type']}] {r['location']}")
            fmt.console.print(f"     {r['detail']}")
            fmt.console.print(f"     [dim]→ {r['suggestion']}[/dim]\n")
    else:
        fmt.console.print("[green]No significant risks found.[/green]")


_INSIGHT_HANDLERS = {
    "hotspots": _insight_hotspots,
    "files": _insight_files,
    "summary": _insight_summary,
    "risks": _insight_risks,
}


def cmd_insights(args: "argparse.Namespace") -> int:
    """Kod kalitesi analizi."""
    fmt = OutputFormatter()
    from insights import Insights

    ins = Insights()
    if not ins.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    handler = _INSIGHT_HANDLERS.get(args.insight_command)
    if handler:
        handler(fmt, ins, args)
    else:
        fmt.console.print("insights komutlari: hotspots, files, summary, risks")
    return 0
