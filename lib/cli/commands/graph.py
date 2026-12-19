"""graph — Dependency graph commands."""

import argparse
from typing import Any

from depgraph import DepGraph
from output_formatter import OutputFormatter


def _risk_icon(risk: str) -> str:
    """Risk seviyesine gore emoji sec."""

    if risk == "🔴 critical":
        return "🔴"
    if risk == "🟡 warning":
        return "🟡"
    return "🟢"


def _severity_icon(severity: str) -> str:
    """Severity seviyesine gore emoji sec."""
    if severity == "high":
        return "🔴"
    return "🟡"


def cmd_graph(args: "argparse.Namespace") -> int:
    """Bagimlilik grafi komutlari."""
    fmt = OutputFormatter()

    dg = DepGraph()
    if not dg.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    handler = _GRAPH_HANDLERS.get(args.graph_command)
    result = (
        handler(dg, args)
        if handler
        else "graph komutlari: imports, calls, top_imports, top_calls, coupling"
    )
    fmt.console.print(result)
    return 0


def _graph_imports(dg: Any, args: Any) -> str:
    return str(dg.format_import_tree(args.target))


def _graph_calls(dg: Any, args: Any) -> str:
    return str(dg.format_call_chain(args.target, args.depth))


def _graph_top_imports(dg: Any, args: Any) -> str:
    items = dg.most_imported(args.top_n)
    return "En cok import edilen moduller:\n" + str(dg.format_ranking(items, "module"))


def _graph_top_calls(dg: Any, args: Any) -> str:
    items = dg.most_called(args.top_n)
    return "En cok cagrilan fonksiyonlar:\n" + str(dg.format_ranking(items, "function"))


def _graph_coupling(dg: Any, args: Any) -> str:
    info = dg.file_coupling(args.target)
    if not info or "function_count" not in info:
        return f"'{args.target}' bulunamadi veya metadata yuklu degil."
    return (
        f"\n{info['file']}\n"
        f"  Functions: {info['function_count']}\n"
        f"  Imports from: {', '.join(info['imports_from'][:15])}\n"
        f"  Imported by ({len(info['imported_by'])}): {', '.join(info['imported_by'][:8])}\n"
        f"  Internal calls: {info['internal_calls']}"
    )


_GRAPH_HANDLERS = {
    "imports": _graph_imports,
    "calls": _graph_calls,
    "top_imports": _graph_top_imports,
    "top_calls": _graph_top_calls,
    "coupling": _graph_coupling,
}
