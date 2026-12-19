import argparse

from rich.console import Console
from rich.table import Table

from output_formatter import OutputFormatter
from query_history import QueryHistory
from rag_engine import RAGEngine


def cmd_history(args: argparse.Namespace) -> int:
    """Query historyni yonetir."""
    fmt = OutputFormatter()
    hist = QueryHistory()

    if args.clear:
        hist.clear()
        fmt.print_success("Gecmis temizlendi")
        return 0

    if args.replay is not None:
        entry = hist.get(args.replay)
        if not entry:
            fmt.print_error(f"Query #{args.replay} bulunamadi")
            return 1
        fmt.print_info(f"Tekrar: #{entry['id']} — \"{entry['query']}\"")
        engine = RAGEngine()
        try:
            if not engine.load_index():
                fmt.print_error("index not loaded")
                return 1
            results, method, elapsed = engine.search(
                entry["query"],
                method=entry.get("method", "hybrid"),
                language=entry.get("language"),
            )
            fmt.print_search_results(results, entry["query"], method, elapsed)
        finally:
            engine.close()
        return 0

    recent = hist.recent(limit=args.limit)
    if not recent:
        fmt.print_info("Henuz query gecmisi none")
        return 0

    table = Table(title="Query history")
    table.add_column("ID", style="cyan")
    table.add_column("Query", style="white")
    table.add_column("Sonuc", style="green")
    table.add_column("Metod", style="magenta")
    table.add_column("Sure", style="dim")

    for r in recent:
        table.add_row(
            str(r["id"]),
            r["query"][:60],
            str(r["results_count"]),
            r.get("method", "?"),
            f"{r.get('elapsed_ms', 0):.0f}ms",
        )
    Console().print(table)
    fmt.print_info("Tekrar: python cli.py history --replay <ID>")
    return 0
