"""impact — Impact analysis command."""

import argparse

from output_formatter import OutputFormatter


def cmd_impact(args: "argparse.Namespace") -> int:
    """Degisiklik etki analizi."""
    fmt = OutputFormatter()
    from impact import ImpactAnalyzer

    ia = ImpactAnalyzer()
    if not ia.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    if args.compare:
        report = ia.compare(args.function, args.compare)
        fmt.console.print("\n[bold]Impact Comparison[/bold]")
        fmt.console.print(
            f"  A: {report['function_a']['name']} — {report['function_a']['risk']} "
            f"({report['function_a']['blast']} funcs)"
        )
        fmt.console.print(
            f"  B: {report['function_b']['name']} — {report['function_b']['risk']} "
            f"({report['function_b']['blast']} funcs)"
        )
        fmt.console.print(f"  [green]Safer: {report['safer_to_change']}[/green]")
        return 0

    report = ia.analyze(args.function)
    if "error" in report:
        fmt.print_error(report["error"])
        return 1

    fmt.console.print(f"\n[bold]💥 Impact: {report['function']}()[/bold]")
    fmt.console.print(
        f"  File: {report['file']}:{report['line']} | CC: {report['complexity']}"
    )
    fmt.console.print(f"  Risk: {report['risk_level']} (score: {report['risk_score']})")
    fmt.console.print(
        f"  Blast radius: {report['blast_radius']} functions in {report['affected_files']} files"
    )
    fmt.console.print(
        f"\n  [yellow]Direct upstream ({report['direct_upstream']}):[/yellow]"
    )
    for u in report["upstream"][:10]:
        fmt.console.print(f"    ← {u}()")
    fmt.console.print(
        f"\n  [dim]Direct downstream ({report['direct_downstream']}):[/dim]"
    )
    for d in report["downstream"][:8]:
        fmt.console.print(f"    → {d}()")
    if report["affected_files_detail"]:
        fmt.console.print("\n  [bold]Affected files:[/bold]")
        for af in report["affected_files_detail"][:5]:
            fmt.console.print(f"    {af['file']} ({af['count']} functions)")
    fmt.console.print(f"\n  [dim]Recommendation:[/dim]\n  {report['recommendation']}")
    return 0
