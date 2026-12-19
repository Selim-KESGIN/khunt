"""prompts — LLM prompt template management command."""

import argparse

from output_formatter import OutputFormatter
from prompt_engine import PromptEngine


def cmd_prompts(args: "argparse.Namespace") -> int:
    """LLM prompt sablon yoneticisi."""

    fmt = OutputFormatter()
    try:

        pe = PromptEngine()

        if args.list:
            templates = pe.list_templates()
            fmt.console.print(
                f"\n[bold]📝 Prompt Sablonlari ({len(templates)}):[/bold]"
            )
            for t in templates:
                tmpl = pe.get_template(t)
                if tmpl:
                    desc = getattr(tmpl, "description", tmpl.name)
                    fmt.console.print(
                        f"  [cyan]{t}[/cyan] — {desc[:80] if desc else '(aciklama yok)'}"
                    )
            return 0

        if args.show:
            tmpl = pe.get_template(args.show)
            if not tmpl:
                fmt.print_error(f"Sablon bulunamadi: {args.show}")
                return 1
            fmt.console.print(f"\n[bold]📝 {args.show}[/bold]")
            fmt.console.print(f"  [dim]{tmpl.name}[/dim]")
            fmt.console.print(f"\n  {tmpl.user_template[:500]}")
            return 0

        fmt.print_warning("Kullanim: prompts --list | --show <name>")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
