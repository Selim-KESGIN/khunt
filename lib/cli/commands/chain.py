"""chain — Rule chain evaluation command."""

import argparse

from analyzer_context import AnalyzerContext
from output_formatter import OutputFormatter
from rule_chain import RuleChainEngine


def cmd_chain(args: "argparse.Namespace") -> int:
    """Kural zinciri degerlendirmesi (Faz 2.2)."""

    fmt = OutputFormatter()

    ctx = AnalyzerContext()
    if not ctx.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    engine = RuleChainEngine()
    if args.rules_file:
        engine.load_rules(args.rules_file)
    result = ctx.analyze(args.target)
    if "error" in result:
        fmt.print_error(result["error"])
        return 1
    findings = engine.evaluate(result)
    fmt.console.print(f"\n[bold]🔗 Rule Chain: {result['function']}()[/bold]")
    if findings:
        for f_item in findings:
            sev_icon = {"critical": "🔴", "high": "🟡", "medium": "🟠"}.get(
                f_item["severity"], "•"
            )
            fmt.console.print(f"  {sev_icon} [{f_item['rule_id']}] {f_item['message']}")
            fmt.console.print(f"    [dim]→ {f_item['recommendation'][:120]}[/dim]")
    else:
        fmt.console.print("  [green]No rules triggered[/green]")
    return 0
