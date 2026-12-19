"""review — Code review command."""

import argparse

from output_formatter import OutputFormatter


def cmd_review(args: "argparse.Namespace") -> int:
    """Akilli kod incelemesi."""
    fmt = OutputFormatter()
    from reviewer import CodeReviewer

    rev = CodeReviewer()
    if not rev.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    target = args.target
    rtype = args.type

    if not target or target == "all" or rtype == "all":
        report = rev.review_all()
        fmt.console.print("\n[bold]📋 Project Review[/bold]\n")
        fmt.console.print(
            f"  Functions: {report['total_functions']} | Files: {report['total_files']}"
        )
        fmt.console.print(
            f"  Issues: {report['total_issues']} "
            f"({report['severity_breakdown'].get('error', 0)} err, "
            f"{report['severity_breakdown'].get('warning', 0)} warn)"
        )
        fmt.console.print(f"  Avg Score: {report['avg_func_score']}/100")
        fmt.console.print("\n[bold]🔽 Worst Functions:[/bold]")
        for i, f in enumerate(report["worst_functions"][:8], 1):
            fmt.console.print(f"  [{i}] {f['name']}() — [red]{f['score']}/100[/red]")
        fmt.console.print("\n[bold]🔼 Best Functions:[/bold]")
        for i, f in enumerate(report["best_functions"], 1):
            fmt.console.print(
                f"  [{i}] {f['name']}() — [green]{f['score']}/100[/green]"
            )
        if report["top_issues"]:
            fmt.console.print("\n[bold]⚠️  Top Issues:[/bold]")
            for iss in report["top_issues"][:8]:
                icon = "🔴" if iss["severity"] == "error" else "🟡"
                fmt.console.print(f"  {icon} [{iss['rule']}] {iss['message']}")
        return 0

    if rtype == "file":
        report = rev.review_file(target)
    else:
        report = rev.review_function(target)

    if "error" in report:
        fmt.print_error(report["error"])
        return 1

    grade_color = (
        "green"
        if report["score"] >= 75
        else "yellow" if report["score"] >= 50 else "red"
    )
    fmt.console.print(f"\n[bold]Review: {target}[/bold]")
    fmt.console.print(
        f"  Score: [{grade_color}]{report['score']}/100 ({report['grade']})[/{grade_color}]"
    )
    fmt.console.print(f"  Issues: {report['issue_count']}")
    if "function_name" in report:
        fmt.console.print(
            f"  Complexity: {report['complexity']} | Lines: {report['lines']} | Callers: {report['caller_count']}"
        )
    for iss in report.get("issues", []):
        icon = (
            "🔴"
            if iss["severity"] == "error"
            else "🟡" if iss["severity"] == "warning" else "ℹ️"
        )
        fmt.console.print(f"  {icon} [{iss['rule']}] {iss['message']}")
    for sug in report.get("suggestions", []):
        fmt.console.print(f"    [dim]→ {sug}[/dim]")
    return 0
