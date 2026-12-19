"""bugs — Bug scanning command."""

import argparse

from output_formatter import OutputFormatter


def cmd_bugs(args: "argparse.Namespace") -> int:
    """Bug pattern taramasi yapar."""
    fmt = OutputFormatter()
    # `target` fonksiyon ADIDIR, yol degil; yanlis kullanimda sessiz 0 yerine
    # CI'in gorebilecegi bir cikis kodu ver (exit-code denetimi, 19 Ara).
    if args.target and args.target.startswith("/"):
        fmt.print_error(
            "Hedef fonksiyon adi olmali, yol degil; tum proje icin: kscan bugs"
        )
        return 2
    from bug_scanner import BugScanner

    scanner = BugScanner()
    if not scanner.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    if args.target:
        bugs = scanner.scan_function(args.target)
        if args.json:
            import json as _json

            print(_json.dumps(bugs, indent=2, ensure_ascii=False))
            return 0
        fmt.console.print(f"\n[bold]Bugs in {args.target}()[/bold]")
        for b in bugs[:15]:
            icon = (
                "🔴"
                if b["severity"] == "error"
                else "🟡" if b["severity"] == "warning" else "ℹ️"
            )
            fmt.console.print(f"  {icon} [{b['cwe']}] {b['message']}")
            fmt.console.print(f"    [dim]→ {b['fix']}[/dim]")
        return 0
    summary = scanner.summary()
    if args.json:
        import json as _json

        print(_json.dumps(summary, indent=2, ensure_ascii=False, default=str))
        return 0
    fmt.console.print("\n[bold]🪲 Bug Scan Summary[/bold]")
    fmt.console.print(
        f"  Total: {summary['total_bugs']} | Risk: [{summary['assessment']}] | Score: {summary['risk_score']}"
    )
    for sev, cnt in summary["by_severity"].items():
        icon = "🔴" if sev == "error" else "🟡" if sev == "warning" else "ℹ️"
        fmt.console.print(f"  {icon} {sev}: {cnt}")
    for b in summary.get("top_bugs", [])[:10]:
        icon = (
            "🔴"
            if b["severity"] == "error"
            else "🟡" if b["severity"] == "warning" else "ℹ️"
        )
        fmt.console.print(f"  {icon} [{b['cwe']}] {b['message']}")
        fmt.console.print(f"    [dim]→ {b['fix']}[/dim]")
    return 0
