"""xref — Cross-reference commands."""

import argparse
from typing import Any

from output_formatter import OutputFormatter
from xref import CrossReference


def _xref_where_defined(xref: Any, target: str) -> str:
    defs = xref.where_defined(target)
    if not defs:
        return f"'{target}' bulunamadi."
    result = f"'{target}' tanimlari:\n"
    for d in defs:
        result += f"  {d['file']}:{d['start_line']}"
        if d.get("signature"):
            result += f" — {d['signature'][:80]}"
        result += "\n"
    return result


def _xref_class(xref: Any, target: str) -> str:
    info = xref.class_hierarchy(target)
    if not info or info.get("method_count", 0) <= 0:
        return f"'{target}' cls_name bulunamadi."
    result = f"\nClass: {target}"
    if info.get("base_class"):
        result += f"({info['base_class']})"
    result += f"\nFile: {info['file']}\nMethods ({info['method_count']}):\n"
    for m in info.get("methods", []):
        result += f"  • {m['name']}()"
        if m.get("complexity", 0) > 5:
            result += f" [CC:{m['complexity']}]"
        result += "\n"
    return result


def _xref_similar(xref: Any, target: str) -> str:
    sim = xref.find_similar(target, top_k=5)
    if not sim:
        return f"'{target}' similar bulunamadi."
    result = f"\n'{target}' benzerleri:\n"
    for s in sim:
        result += f"  [{s['similarity']:.3f}] {s['file']}:{s['start_line']}"
        if s.get("function_name"):
            result += f" — {s['function_name']}()"
        result += "\n"
    return result


def _xref_call_graph(xref: Any, target: str, depth: int) -> str:
    def _fmt(n: Any, indent: int = 0) -> str:
        r = f"{'  '*indent}{n.get('name', '?')} ({n.get('file', '?')}:{n.get('line', 0)})\n"
        for c in n.get("calls", []):
            r += _fmt(c, indent + 1)
        return r

    return _fmt(xref.call_graph(target, depth=depth))


XREF_COMMANDS = {
    "who_calls": lambda x, t, d: x.print_callers(t),
    "who_imports": lambda x, t, d: x.print_importers(t),
    "where_defined": lambda x, t, d: _xref_where_defined(x, t),
    "class": lambda x, t, d: _xref_class(x, t),
    "similar": lambda x, t, d: _xref_similar(x, t),
    "call_graph": lambda x, t, d: _xref_call_graph(x, t, d),
}


def cmd_xref(args: "argparse.Namespace") -> int:
    """Cross-reference komutlari."""

    fmt = OutputFormatter()

    xref = CrossReference()
    if not xref.load():
        fmt.print_error("Metadata bulunamadi. Once indexleyin.")
        return 1
    handler = XREF_COMMANDS.get(args.xref_command)
    result = (
        handler(xref, args.target, getattr(args, "depth", 2))  # type: ignore[no-untyped-call]
        if handler
        else "xref komutlari: who_calls, who_imports, where_defined, class, similar, call_graph"
    )
    fmt.console.print(result)
    return 0
