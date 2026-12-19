"""quickscan — Quick scan from scratch command."""

import argparse

from output_formatter import OutputFormatter

from .analysis import cmd_fullscan


def cmd_quickscan(args: "argparse.Namespace") -> int:
    """Tek komutla proje dizinini index'ler, tarar, MD rapor uretir.

    Kullanim: python cli.py quick-scan /path/to/project
    """
    fmt = OutputFormatter()
    import time as _time
    from pathlib import Path as _Path

    target = _Path(args.path).resolve()
    if not target.exists() or not target.is_dir():
        fmt.print_error(f"Dizin bulunamadi: {target}")
        return 1

    project_name = target.name
    t_total_start = _time.time()

    fmt.console.print(
        "\n[bold cyan]╔══════════════════════════════════════════════════╗[/bold cyan]"
    )
    fmt.console.print(f"[bold cyan]║   🚀 QUICK-SCAN: {project_name}[/bold cyan]")
    fmt.console.print(
        "[bold cyan]╚══════════════════════════════════════════════════╝[/bold cyan]"
    )
    fmt.console.print(f"[dim]  Hedef: {target}[/dim]\n")

    # Step 1: Create/switch profile
    fmt.console.print("[1/3] 📁 Profil hazirlaniyor...", end=" ")
    try:
        from profiles import CURRENT_LINK, ProfileManager

        pm = ProfileManager()
        if CURRENT_LINK.exists():
            CURRENT_LINK.unlink()
        try:
            pm.create(project_name, str(target), f"Quick-scan of {project_name}")
        except (ValueError, FileExistsError):
            pass
        if CURRENT_LINK.exists():
            CURRENT_LINK.unlink()
        pm.switch(project_name)
        fmt.console.print("[green]✓[/green]")
    except Exception as e:
        fmt.console.print(f"[yellow]⚠ ({e})[/yellow]")

    # Step 2: Index
    fmt.console.print("[2/3] 🔍 Index'leniyor...", end=" ")
    t_idx = _time.time()
    try:
        from indexer import CodeIndexer as Indexer

        idx = Indexer()
        result = idx.index(str(target), glob_pattern="*.py")  # C5: varsayilan kapsam
        elapsed = _time.time() - t_idx
        chunk_count = (
            result.get("chunk_count", result.get("total_chunks", "?"))
            if isinstance(result, dict)
            else "?"
        )
        fmt.console.print(
            f"[green]✓[/green] [dim]({elapsed:.1f}s, {chunk_count} chunk)[/dim]"
        )
    except Exception as e:
        fmt.console.print(f"[red]✗ ({e})[/red]")

    # Step 3: Full scan
    fmt.console.print("[3/3] 📊 Tum analizorler calistiriliyor...")
    try:
        cmd_fullscan(args)
    except Exception as e:
        fmt.console.print(f"[yellow]⚠ Full-scan hatasi: {e}[/yellow]")

    # Markdown report
    fmt.console.print("\n📝 Markdown raporu olusturuluyor...", end=" ")
    try:
        from datetime import datetime as _dt

        from report import ReportGenerator

        gen = ReportGenerator()
        gen.collect()
        ts = _dt.now().strftime("%Y%m%d_%H%M%S")
        default_md = target / f"{project_name}_report_{ts}.md"
        md_path = getattr(args, "md_output", None) or str(default_md)
        gen.save(md_path, fmt="md")
        size_kb = _Path(md_path).stat().st_size / 1024
        fmt.console.print(f"[green]✓[/green] [dim]({size_kb:.0f} KB)[/dim]")
        fmt.console.print(f"[dim]    → {md_path}[/dim]")
    except Exception as e:
        fmt.console.print(f"[yellow]⚠ ({e})[/yellow]")

    total = _time.time() - t_total_start
    fmt.console.print(
        f"\n[bold green]✅ Tamamlandi! Toplam sure: {total:.0f}s[/bold green]"
    )

    return 0
