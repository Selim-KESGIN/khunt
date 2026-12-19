"""profiles — Profile management commands."""

import argparse
from typing import Any

from rich.table import Table

from output_formatter import OutputFormatter
from profiles import ProfileManager


def _profile_list(fmt: OutputFormatter, pm: Any, args: Any) -> int:
    profiles = pm.list()
    if not profiles:
        fmt.print_info("Henuz profil none.")
        return 0

    table = Table(title="Projeler")
    table.add_column("Active", style="green")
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
        fmt.print_info(f"Active: {cur} → {meta.get('project_path', '?')}")
    else:
        fmt.print_info("Active profil none.")
    return 0


_PROFILE_HANDLERS = {
    "list": _profile_list,
    "create": _profile_create,
    "switch": _profile_switch,
    "delete": _profile_delete,
    "current": _profile_current,
}


def cmd_profiles(args: "argparse.Namespace") -> int:
    """Profil yonetimi."""

    fmt = OutputFormatter()

    pm = ProfileManager()
    handler = _PROFILE_HANDLERS.get(args.profile_command)
    if handler:
        return handler(fmt, pm, args)
    return 0
