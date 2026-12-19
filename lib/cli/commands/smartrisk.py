"""smartrisk — Smart risk scoring command."""

import argparse

from analyzer_context import AnalyzerContext
from output_formatter import OutputFormatter
from rule_chain import RuleChainEngine
from smart_risk import SmartRiskModel


def cmd_smartrisk(args: "argparse.Namespace") -> int:
    """Akilli risk skorlamasi (Faz 2.3)."""

    fmt = OutputFormatter()

    ctx = AnalyzerContext()
    if not ctx.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    engine = RuleChainEngine()
    model = SmartRiskModel()
    model.load_history()
    result = ctx.analyze(args.target)
    if "error" in result:
        fmt.print_error(result["error"])
        return 1
    findings = engine.evaluate(result)
    score = model.evaluate(result, findings)
    _icon = {"critical": "🔴", "high": "🟡", "medium": "🟠", "low": "🟢"}  # noqa: F841
    fmt.console.print(f"\n[bold]🎯 Smart Risk: {score['function']}()[/bold]")
    fmt.console.print(
        f"  Final: {score['final_score']} ({score['risk_level']}) | "
        f"Base: {score['base_risk']} | Rules: {score['rule_penalty']}"
    )
    if score.get("bayes_adjustment"):
        fmt.console.print(
            f"  Bayes: {score['bayes_adjustment']} (weight: {score['bayes_weight']})"
        )
    fmt.console.print(f"  [dim]{score['summary']}[/dim]")
    return 0
