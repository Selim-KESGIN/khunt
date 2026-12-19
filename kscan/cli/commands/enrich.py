"""enrich — Enriched context analysis command."""

import argparse

from output_formatter import OutputFormatter


def cmd_enrich(args: "argparse.Namespace") -> int:
    """Zenginlestirilmis kod baglami analysis."""
    fmt = OutputFormatter()
    try:
        from rag_engine import EnrichedContext

        ec = EnrichedContext()
        result = ec.get_enriched_context(args.function)

        if "error" in result:
            fmt.print_error(result["error"])
            return 1

        if args.json:
            import json as _json

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🔬 Zengin Baglam: {args.function}[/bold]")
            fmt.console.print(f"  Chunk sayisi: {result.get('chunk_count', 0)}")
            fmt.console.print(f"  Caller sayisi: {result.get('caller_count', 0)}")
            fmt.console.print(f"  Complexity: {result.get('complexity', 0)}")
            fmt.console.print(f"  Score: {result.get('score', 0):.1f}/100")
            if result.get("issues"):
                fmt.console.print("\n[bold]Problems:[/bold]")
                for iss in result["issues"][:10]:
                    fmt.console.print(f"  • {iss.get('message', str(iss))[:100]}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1
