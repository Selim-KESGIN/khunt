"""benchmark — Performance and trend tracking command."""

import argparse

from output_formatter import OutputFormatter


def cmd_benchmark(args: "argparse.Namespace") -> int:
    """Proje benchmark ve trend analizi yapar."""
    fmt = OutputFormatter()
    try:
        from benchmark import BenchmarkRunner

        br = BenchmarkRunner()

        if args.trend:
            trend = br.trend()
            if "error" in trend:
                fmt.print_warning(trend["error"])
                return 0
            fmt.console.print("\n[bold]📈 Trend Analizi[/bold]")
            fmt.console.print(f"  Benchmark sayisi: {trend.get('total_runs', 0)}")
            fmt.console.print(f"  Ilk skor: {trend.get('first_score', '?')}")
            fmt.console.print(f"  Son skor: {trend.get('last_score', '?')}")
            fmt.console.print(f"  Yon: {trend.get('direction', '?')}")
            fmt.console.print(f"  Degisim: {trend.get('change_pct', 0):+.1f}%")
            return 0

        # Run benchmark
        fmt.print_info("Benchmark calistiriliyor...")
        result = br.run(args.path or ".")
        br.save(result)

        fmt.console.print("\n[bold]⚡ Benchmark Sonucu[/bold]")
        fmt.console.print(f"  Toplam sure: {result.get('total_time_ms', 0):.0f}ms")
        fmt.console.print(
            f"  Dosya: {result.get('files', 0)} | Fonksiyon: {result.get('functions', 0)}"
        )
        fmt.console.print(
            f"  Index: {result.get('indexing_ms', 0):.0f}ms | Search: {result.get('search_ms', 0):.0f}ms"
        )
        fmt.console.print(f"  Health score: {result.get('health_score', 0):.1f}/100")
        if args.json:
            import json as _json

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
