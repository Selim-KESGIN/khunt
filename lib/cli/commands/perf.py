"""perf — Performance profiling command."""

import argparse

from output_formatter import OutputFormatter


def cmd_perf(args: "argparse.Namespace") -> int:
    """Performans profilleme araci."""
    fmt = OutputFormatter()
    try:
        from perf_optimizer import ParallelRunner, get_cache

        if args.cache_stats:
            cache = get_cache()
            stats = cache.stats()
            fmt.console.print("\n[bold]📊 Result Cache Istatistikleri[/bold]")
            fmt.console.print(
                f"  Hit: {stats.get('hits', 0)} | Miss: {stats.get('misses', 0)}"
            )
            fmt.console.print(f"  Hit rate: {stats.get('hit_rate', 0):.1%}")
            fmt.console.print(f"  Entry sayisi: {stats.get('size', 0)}")
            return 0

        if args.clear_cache:
            cache = get_cache()
            cache.invalidate()
            fmt.print_success("Cache temizlendi.")
            return 0

        if args.parallel:
            runner = ParallelRunner(args.workers)
            fmt.print_info(f"Paralel analiz ({args.workers} workers): {args.parallel}")
            import time as _time

            t0 = _time.time()
            results = runner.run_all(args.parallel)
            elapsed = (_time.time() - t0) * 1000
            fmt.console.print(f"\n[bold]⚡ Paralel Analiz ({elapsed:.0f}ms)[/bold]")
            for analyzer, result in results.items():
                status = "✅" if result and "error" not in str(result) else "❌"
                fmt.console.print(f"  {status} {analyzer}")
            return 0

        fmt.print_warning(
            "Kullanim: perf --cache-stats | --clear-cache | --parallel <func>"
        )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
