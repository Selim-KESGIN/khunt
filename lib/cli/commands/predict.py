"""predict — Risk prediction command."""

import argparse
from typing import Any

from output_formatter import OutputFormatter


def cmd_predict(args: "argparse.Namespace") -> int:
    """Risk tahmini (Faz B.2)."""
    fmt = OutputFormatter()
    from predictor import RiskPredictor

    rp = RiskPredictor()
    if not rp.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    if args.predict_command == "all":
        summary = rp.summary()
        fmt.console.print("\n[bold]🎯 Risk Summary[/bold]")
        fmt.console.print(f"  Total functions: {summary['total']}")
        fmt.console.print(f"  Avg risk score: {summary['avg_score']}")
        fmt.console.print("\n  By Level:")
        level_icon = {"critical": "🔴", "high": "🟡", "medium": "🟠", "low": "🟢"}
        for level in ("critical", "high", "medium", "low"):
            cnt = summary["by_level"].get(level, 0)
            fmt.console.print(f"    {level_icon.get(level, '•')} {level}: {cnt}")
        if args.top_n > 0:
            top = rp.top_risks(args.top_n)
            fmt.console.print(f"\n[bold]Top {len(top)} Riskli Fonksiyon[/bold]")
            for i, r in enumerate(top, 1):
                icon = level_icon.get(r["risk_level"], "•")
                fmt.console.print(
                    f"  [{i:2d}] {icon} [cyan]{r['function']}[/cyan] "
                    f"(score:{r['risk_score']}) @ {r['file']}:{r['line']}"
                )
                if r.get("critical_factors"):
                    fmt.console.print(
                        f"       Factors: {', '.join(r['critical_factors'])}"
                    )
                fmt.console.print(f"       [dim]{r['recommendation'][:100]}[/dim]")
    elif args.predict_command == "file":
        result = rp.predict_file(args.target)
        fmt.console.print(f"\n[bold]📁 Risk: {result['file']}[/bold]")
        fmt.console.print(
            f"  Score: {result['risk_score']} | Level: {result['risk_level']}"
        )
        fmt.console.print(f"  Functions: {result['functions']}")
        for cr in result.get("critical", []):
            fmt.console.print(
                f"  🔴 [cyan]{cr['function']}[/cyan] (score:{cr['risk_score']})"
            )
    else:
        result = rp.predict_function(args.target)
        icon2: Any = {"critical": "🔴", "high": "🟡", "medium": "🟠", "low": "🟢"}
        fmt.console.print(f"\n[bold]🎯 Risk: {result['function']}()[/bold]")
        fmt.console.print(
            f"  Score: {result['risk_score']} | Level: {icon2.get(result['risk_level'], '•')} {result['risk_level']}"
        )
        fmt.console.print(f"  File: {result['file']}:{result['line']}")
        if result.get("critical_factors"):
            fmt.console.print(
                f"  Critical factors: {', '.join(result['critical_factors'])}"
            )
        fmt.console.print(f"  [dim]{result['recommendation']}[/dim]")
    return 0
