"""git — Git analysis command."""

import argparse
import json as _json
from typing import Any, Dict, List

from git_intel import GitIntel
from output_formatter import OutputFormatter
from rich.table import Table

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    p = subparsers.add_parser("git", help="Git analizi")
    sp = p.add_subparsers(dest="git_command")
    b = sp.add_parser("blame", help="Git blame")
    b.add_argument("target", nargs="?", default=None)
    h = sp.add_parser("history", help="Git history")
    h.add_argument("target", nargs="?", default=None)
    cl = sp.add_parser("changelog", help="Changelog")
    cl.add_argument("--since", default=None)
    sp.add_parser("churn", help="Churn analizi")
    sp.add_parser("risk", help="Risk by churn")
    sp.add_parser("authors", help="Yazar istatistikleri")
    p.add_argument("--json", action="store_true")


def _print_blame(fmt: OutputFormatter, report: Dict[str, Any], target: str) -> None:
    fmt.console.print(f"\n[bold]Git Blame: {target}()[/bold]")
    fmt.console.print(f"  File: {report.get('file', '?')} ({report.get('lines', '?')})")
    fmt.console.print(
        f"  Last: {report.get('last_author', '?')} @ {report.get('last_commit', '?')}"
    )
    fmt.console.print(f"  Date: {report.get('last_modified', '?')}")
    fmt.console.print(
        f"  Contributors: {report.get('total_contributors', 0)} ({', '.join(report.get('contributors', []))})"
    )
    fmt.console.print(f"  Message: {report.get('last_message', '')}")


def _print_history(
    fmt: OutputFormatter, report: List[Dict[str, Any]], target: str
) -> None:
    fmt.console.print(f"\n[bold]Git History: {target}()[/bold]")
    for h in report[:10]:
        fmt.console.print(f"  [{h['hash']}] {h['author']} — {h['message'][:80]}")


def _print_table_list(
    fmt: OutputFormatter, report: List[Any], title: str, columns: List[str], row_fn: Any
) -> None:

    table = Table(title=title)
    for c in columns:
        table.add_column(c)
    for r in report[:15]:
        table.add_row(*row_fn(r))
    fmt.console.print(table)


def _print_authors(fmt: OutputFormatter, report: List[Dict[str, Any]]) -> None:

    table = Table(title="Author Stats")
    table.add_column("Author")
    table.add_column("Commits")
    table.add_column("+Add")
    table.add_column("-Del")
    table.add_column("Files")
    for r in report[:10]:
        table.add_row(
            r["author"],
            str(r["commits"]),
            str(r["additions"]),
            str(r["deletions"]),
            str(r["files_touched"]),
        )
    fmt.console.print(table)


GIT_PRINT_HANDLERS = {
    "blame": lambda fmt, report, args: _print_blame(
        fmt, report, getattr(args, "target", "")
    ),
    "history": lambda fmt, report, args: _print_history(
        fmt, report, getattr(args, "target", "")
    ),
    "changelog": lambda fmt, report, args: _print_table_list(
        fmt,
        report,
        "Changelog",
        ["File", "Commits", "Δ"],
        lambda r: [
            r["file"],
            str(r["commits"]),
            f"+{r['additions']}/-{r['deletions']}",
        ],
    ),
    "churn": lambda fmt, report, args: _print_table_list(
        fmt,
        report,
        "Churn",
        ["File", "Commits"],
        lambda r: [r["file"], str(r["commits"])],
    ),
    "risk": lambda fmt, report, args: _print_table_list(
        fmt,
        report,
        "Risk",
        ["File", "Risk", "CC"],
        lambda r: [r["file"], str(r["risk_score"]), str(r["complexity"])],
    ),
    "authors": lambda fmt, report, args: _print_authors(fmt, report),
}

GIT_COMMANDS = {
    "blame": lambda gi, args: (
        gi.blame(args.target) if args.target else {"error": "Fonksiyon adi gerekli"}
    ),
    "history": lambda gi, args: gi.history(args.target) if args.target else [],
    "changelog": lambda gi, args: gi.changelog(args.since),
    "churn": lambda gi, args: gi.churn(),
    "authors": lambda gi, args: gi.author_stats(),
    "risk": lambda gi, args: gi.risk_by_churn(),
}


def cmd_git(args: "argparse.Namespace") -> int:
    """Git analizi."""

    fmt = OutputFormatter()

    try:
        gi = GitIntel()
    except (ImportError, ValueError) as e:
        fmt.print_error(str(e))
        return 1
    cmd = args.git_command
    handler = GIT_COMMANDS.get(cmd)
    if not handler:
        fmt.print_error(f"Bilinmeyen komut: {cmd}")
        return 1
    report = handler(gi, args)  # type: ignore[no-untyped-call]
    if args.json:

        print(
            _json.dumps(
                report if isinstance(report, list) else [report],
                indent=2,
                ensure_ascii=False,
                default=str,
            )
        )
        return 0
    if isinstance(report, dict) and "error" in report:
        fmt.print_error(report["error"])
        return 1
    if isinstance(report, (list, dict)):
        print_handler = GIT_PRINT_HANDLERS.get(cmd)
        if print_handler:
            print_handler(fmt, report, args)
    return 0
