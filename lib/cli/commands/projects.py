"""projects — Multi-project management command."""

import argparse

from output_formatter import OutputFormatter
from project_manager import ProjectManager


def cmd_projects(args: "argparse.Namespace") -> int:
    """Coklu proje yonetimi."""

    fmt = OutputFormatter()
    try:

        pm = ProjectManager()

        if args.action == "list":
            projects = pm.list_projects()
            fmt.console.print(f"\n[bold]📁 Projeler ({len(projects)}):[/bold]")
            for p in projects:
                active = " ✅" if p.get("is_active") else ""
                fmt.console.print(
                    f"  [cyan]{p['name']}[/cyan]{active} → {p.get('path', '?')}"
                )
            return 0

        if args.action == "add":
            if not args.name or not args.path:
                fmt.print_error("--name ve --path gerekli.")
                return 1
            pm.add(args.name, args.path)
            fmt.print_success(f"Proje eklendi: {args.name} → {args.path}")
            return 0

        if args.action == "remove":
            pm.remove(args.name)
            fmt.print_success(f"Proje silindi: {args.name}")
            return 0

        if args.action == "switch":
            pm.switch(args.name)
            fmt.print_success(f"Aktif proje: {args.name}")
            return 0

        if args.action == "current":
            cur = pm.current()
            if cur:
                fmt.console.print(f"Aktif proje: [cyan]{cur.name}[/cyan] → {cur.path}")
            else:
                fmt.console.print("Aktif proje yok.")
            return 0

        fmt.print_warning("Kullanim: projects list|add|remove|switch|current")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
