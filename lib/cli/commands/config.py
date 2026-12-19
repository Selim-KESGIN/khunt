"""Code-RAG Pro — Yapilandrirma komutlari (profiles, brief, like)."""

import argparse
from typing import Any

from output_formatter import OutputFormatter
from profiles import ProfileManager
from prompt_engine import PromptEngine
from query_history import QueryHistory
from reviewer import CodeReviewer
from rich.table import Table

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # profiles
    p = subparsers.add_parser("profiles", help="Profil yonetimi")
    sp = p.add_subparsers(dest="profile_command")
    sp.add_parser("list", help="Profilleri listele")
    sp.add_parser("current", help="Aktif profil")
    c = sp.add_parser("create", help="Profil olustur")
    c.add_argument("--name", "-n", required=True)
    c.add_argument("--path", "-p", required=True)
    c.add_argument("--description", "-d")
    s = sp.add_parser("switch", help="Profile gec")
    s.add_argument("--name", "-n", required=True)
    d = sp.add_parser("delete", help="Profil sil")
    d.add_argument("--name", "-n", required=True)

    # brief
    p = subparsers.add_parser("brief", help="Ozet kod aciklamasi")
    p.add_argument("target", nargs="?", default="all")
    p.add_argument("--type", "-t", choices=["file", "function", "all"], default="all")
    p.add_argument("--json", action="store_true")

    # like
    p = subparsers.add_parser("like", help="Prompt duzeyinde geri bildirim")
    p.add_argument("action", choices=["up", "down"])
    p.add_argument("query_id", type=int)
    p.add_argument("--file", default=None, help="Dosya yolu")
    p.add_argument("--line", type=int, default=0, help="Satir numarası")
    p.add_argument("--not-useful", action="store_true", help="Faydali degil")


# ---------------------------------------------------------------------------
# Komut fonksiyonlari
# ---------------------------------------------------------------------------


def cmd_profiles(args: argparse.Namespace) -> int:
    """Profil yonetimi."""
    fmt = OutputFormatter()
    pm = ProfileManager()
    handler = _PROFILE_HANDLERS.get(args.profile_command)
    if handler:
        return handler(fmt, pm, args)
    return 0


def _profile_list(fmt: OutputFormatter, pm: Any, args: Any) -> int:
    profiles = pm.list()
    if not profiles:
        fmt.print_info("Henuz profil yok.")
        return 0

    table = Table(title="Projeler")
    table.add_column("Aktif", style="green")
    table.add_column("Ad", style="cyan")
    table.add_column("Yol", style="white")
    table.add_column("Chunk", style="dim")
    for p in profiles:
        table.add_row(
            "✓" if p.get("is_active") else "",
            p["name"],
            p.get("project_path", "?")[:50],
            str(p.get("chunk_count", 0)),
        )
    fmt.console.print(table)
    return 0


def _profile_create(fmt: OutputFormatter, pm: Any, args: Any) -> int:
    try:
        pm.create(args.name, args.path, args.description or "")
        fmt.print_success(f"Profil olusturuldu: {args.name}")
    except ValueError as e:
        fmt.print_error(str(e))
        return 1
    return 0


def _profile_switch(fmt: OutputFormatter, pm: Any, args: Any) -> int:
    if pm.switch(args.name):
        fmt.print_success(f"Profile gecildi: {args.name}")
    else:
        fmt.print_error(f"Profil bulunamadi: {args.name}")
        return 1
    return 0


def _profile_delete(fmt: OutputFormatter, pm: Any, args: Any) -> int:
    if pm.delete(args.name):
        fmt.print_success(f"Profil silindi: {args.name}")
    else:
        fmt.print_error(f"Profil bulunamadi: {args.name}")
        return 1
    return 0


def _profile_current(fmt: OutputFormatter, pm: Any, args: Any) -> int:
    cur = pm.current
    if cur:
        meta = pm.get(cur)
        fmt.print_info(f"Aktif: {cur} → {meta.get('project_path', '?')}")
    else:
        fmt.print_info("Aktif profil yok.")
    return 0


_PROFILE_HANDLERS = {
    "list": _profile_list,
    "create": _profile_create,
    "switch": _profile_switch,
    "delete": _profile_delete,
    "current": _profile_current,
}


def cmd_brief(args: argparse.Namespace) -> int:
    """Ozet kod aciklamasi."""
    fmt = OutputFormatter()

    rev = CodeReviewer()
    if not rev.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    target = args.target
    rtype = args.type

    if not target or target == "all" or rtype == "all":
        report = rev.review_all()
        fmt.console.print("\n[bold]📋 Project Review[/bold]\n")
        fmt.console.print(
            f"  Functions: {report['total_functions']} | Files: {report['total_files']}"
        )
        fmt.console.print(
            f"  Issues: {report['total_issues']} "
            f"({report['severity_breakdown'].get('error', 0)} err, "
            f"{report['severity_breakdown'].get('warning', 0)} warn)"
        )
        fmt.console.print(f"  Avg Score: {report['avg_func_score']}/100")
        fmt.console.print("\n[bold]🔽 Worst Functions:[/bold]")
        for i, f in enumerate(report["worst_functions"][:8], 1):
            fmt.console.print(f"  [{i}] {f['name']}() — [red]{f['score']}/100[/red]")
        fmt.console.print("\n[bold]🔼 Best Functions:[/bold]")
        for i, f in enumerate(report["best_functions"], 1):
            fmt.console.print(
                f"  [{i}] {f['name']}() — [green]{f['score']}/100[/green]"
            )
        if report["top_issues"]:
            fmt.console.print("\n[bold]⚠️  Top Issues:[/bold]")
            for iss in report["top_issues"][:8]:
                icon = "🔴" if iss["severity"] == "error" else "🟡"
                fmt.console.print(f"  {icon} [{iss['rule']}] {iss['message']}")
        return 0

    if rtype == "file":
        report = rev.review_file(target)
    else:
        report = rev.review_function(target)

    if "error" in report:
        fmt.print_error(report["error"])
        return 1

    grade_color = (
        "green"
        if report["score"] >= 75
        else "yellow" if report["score"] >= 50 else "red"
    )
    fmt.console.print(f"\n[bold]Review: {target}[/bold]")
    fmt.console.print(
        f"  Score: [{grade_color}]{report['score']}/100 ({report['grade']})[/{grade_color}]"
    )
    fmt.console.print(f"  Issues: {report['issue_count']}")
    if "function_name" in report:
        fmt.console.print(
            f"  Complexity: {report['complexity']} | Lines: {report['lines']} | Callers: {report['caller_count']}"
        )
    for iss in report.get("issues", []):
        icon = (
            "🔴"
            if iss["severity"] == "error"
            else "🟡" if iss["severity"] == "warning" else "ℹ️"
        )
        fmt.console.print(f"  {icon} [{iss['rule']}] {iss['message']}")
    for sug in report.get("suggestions", []):
        fmt.console.print(f"    [dim]→ {sug}[/dim]")
    return 0


def cmd_like(args: argparse.Namespace) -> int:
    """Prompt duzeyinde geri bildirim."""
    fmt = OutputFormatter()
    pe = PromptEngine()
    qh = QueryHistory()
    entry = qh.get(args.query_id)
    if not entry:
        fmt.print_error(f"Sorgu #{args.query_id} bulunamadi")
        return 1
    prompt_id = entry.get("prompt_id")
    if not prompt_id:
        fmt.print_error("Bu sorgu icin prompt_id yok")
        return 1
    delta = 1 if args.action == "up" else -1
    pe.vote(prompt_id, delta)  # type: ignore[attr-defined]
    fmt.print_success(f"Oy kaydedildi: {args.action} (#{args.query_id})")
    return 0
