"""resource — Resource profiling command."""

import argparse

from output_formatter import OutputFormatter


def cmd_resource(args: "argparse.Namespace") -> int:
    """Bellek/CPU source usage profili cikarir."""
    fmt = OutputFormatter()
    try:
        import time

        import psutil

        from resource_analyzer import ResourceAnalyzer

        if args.snapshot:
            proc = psutil.Process()
            mem = proc.memory_info()
            fmt.console.print("\n[bold]📊 Sistem Source State[/bold]")
            fmt.console.print(f"  RSS: {mem.rss / 1024 / 1024:.0f} MB")
            fmt.console.print(f"  VMS: {mem.vms / 1024 / 1024:.0f} MB")
            fmt.console.print(f"  CPU: {proc.cpu_percent(interval=0.1):.1f}%")
            fmt.console.print(f"  Threads: {proc.num_threads()}")
            return 0

        if args.monitor:
            fmt.print_info(f"Source usage izleniyor ({args.monitor}s)...")
            with ResourceAnalyzer() as ra:
                time.sleep(args.monitor)
            ra._evaluate()
            fmt.console.print(f"\n[bold]📊 Source Profili ({args.monitor}s)[/bold]")
            if ra._snapshots:
                for s in ra._snapshots:
                    fmt.console.print(f"  [{s.step_name}] RAM: {s.ram_mb:.0f}MB | CPU: {s.cpu_percent:.1f}%")  # type: ignore[attr-defined]  # noqa: E501
            return 0

        fmt.print_warning("Usage: resource --snapshot | --monitor <seconds>")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1
