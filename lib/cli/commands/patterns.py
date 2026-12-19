"""patterns — Design pattern detection command."""

import argparse
import json as _json

from output_formatter import OutputFormatter
from patterns import PatternDetector


def cmd_patterns(args: "argparse.Namespace") -> int:
    """Tasarim deseni tespiti."""

    fmt = OutputFormatter()

    pd = PatternDetector()
    if not pd.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    results = pd.detect()

    if args.json:

        print(_json.dumps(results, indent=2, ensure_ascii=False))
        return 0

    if not results:
        fmt.console.print("[dim]No patterns detected in the codebase.[/dim]")
        return 0

    dp = [
        r
        for r in results
        if "⚠️" not in r.get("pattern", "")
        and "🔴" not in r.get("pattern", "")
        and "🟡" not in r.get("pattern", "")
    ]
    ap = [
        r
        for r in results
        if "⚠️" in r.get("pattern", "")
        or "🔴" in r.get("pattern", "")
        or "🟡" in r.get("pattern", "")
    ]

    if dp:
        fmt.console.print(f"\n[bold]🎨 Design Patterns ({len(dp)})[/bold]")
        for r in dp:
            conf = (
                "[green]●[/green]"
                if r["confidence"] == "high"
                else "[yellow]●[/yellow]"
            )
            fmt.console.print(f"  {conf} [cyan]{r['pattern']}[/cyan] @ {r['location']}")
            fmt.console.print(f"    [dim]{r['evidence']}[/dim]")

    if ap:
        fmt.console.print(f"\n[bold]⚠️  Anti-Patterns ({len(ap)})[/bold]")
        for r in ap:
            sev = r.get("severity", "warning")
            icon = "🔴" if sev == "error" else "🟡"
            fmt.console.print(f"  {icon} [red]{r['pattern']}[/red] @ {r['location']}")
            fmt.console.print(f"    [dim]{r['evidence']}[/dim]")
    return 0
