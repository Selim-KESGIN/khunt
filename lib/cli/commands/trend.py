"""trend — Complexity trend analysis command."""

import argparse
import json as _json

from insights import TrendAnalyzer
from output_formatter import OutputFormatter


def cmd_trend(args: "argparse.Namespace") -> int:
    """Fonksiyon bazinda karmasiklik trend analizi."""

    fmt = OutputFormatter()
    try:

        ta = TrendAnalyzer()
        ta.load()
        result = ta.get_complexity_trend(args.function)

        if "error" in result:
            fmt.print_error(result["error"])
            return 1

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]📈 Trend: {args.function}[/bold]")
            fmt.console.print(f"  Guncel complexity: {result.get('current_cc', '?')}")
            fmt.console.print(f"  Onceki complexity: {result.get('previous_cc', '?')}")
            fmt.console.print(f"  Degisim: {result.get('change_pct', 0):+.1f}%")
            fmt.console.print(f"  Yon: {result.get('direction', '?')}")
            fmt.console.print(f"  Veri noktasi: {result.get('data_points', 0)}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
