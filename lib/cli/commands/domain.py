"""domain — Domain plugin management command."""

import argparse
import json as _json
from pathlib import Path

from output_formatter import OutputFormatter


def _handle_list(args: "argparse.Namespace", registry, fmt: OutputFormatter) -> int:
    plugins = registry.list_plugins()
    if not plugins:
        fmt.print_info(
            "Kayıtlı domain plugin bulunamadı. *_analyzer.py dosyaları keşfediliyor..."
        )
        count = registry.discover(str(Path(__file__).parent.resolve()))
        plugins = registry.list_plugins()
        if count > 0:
            fmt.print_success(f"✅ {count} plugin keşfedildi.")

    if args.json:
        fmt.print_json(plugins)  # type: ignore[attr-defined]
        return 0

    if not plugins:
        fmt.print_info("Hiç plugin bulunamadı.")
        return 0

    from rich.table import Table

    t = Table(title="Domain Plugins")
    t.add_column("Domain", style="cyan")
    t.add_column("Ad", style="green")
    t.add_column("Açıklama", style="dim")
    t.add_column("Aktif", justify="center")
    t.add_column("Kurallar", justify="center")

    for p in plugins:
        status = "[green]✓[/green]" if p["enabled"] else "[red]✗[/red]"
        t.add_row(
            p["domain"], p["name"], p["description"][:60], status, str(p["rules_count"])
        )

    fmt.console.print(t)
    return 0


def _handle_enable(args: "argparse.Namespace", registry, fmt: OutputFormatter) -> int:
    if not args.plugin:
        fmt.print_error("--plugin parametresi gerekli")
        return 1
    ok = registry.enable(args.plugin)
    if ok:
        fmt.print_success(f"✅ Plugin etkinleştirildi: {args.plugin}")
        return 0
    fmt.print_error(f"Plugin bulunamadı: {args.plugin}")
    return 1


def _handle_disable(args: "argparse.Namespace", registry, fmt: OutputFormatter) -> int:
    if not args.plugin:
        fmt.print_error("--plugin parametresi gerekli")
        return 1
    ok = registry.disable(args.plugin)
    if ok:
        fmt.print_success(f"✅ Plugin devre dışı bırakıldı: {args.plugin}")
        return 0
    fmt.print_error(f"Plugin bulunamadı: {args.plugin}")
    return 1


def _handle_scan(args: "argparse.Namespace", registry, fmt: OutputFormatter) -> int:
    if not args.plugin:
        fmt.print_error("--plugin parametresi gerekli")
        return 1

    plugins = registry.list_plugins()
    plugin_info = next((p for p in plugins if p["domain"] == args.plugin), None)
    if not plugin_info:
        fmt.print_error(f"Plugin bulunamadı: {args.plugin}")
        return 1

    if not plugin_info["enabled"]:
        fmt.print_warning(f"Plugin devre dışı, etkinleştiriliyor: {args.plugin}")
        registry.enable(args.plugin)

    try:
        from config import get_config

        meta_path = Path(get_config().index.metadata_path)
        if not meta_path.exists():
            fmt.print_error("Metadata bulunamadı. Önce indexleyin.")
            return 1

        chunks = _json.loads(meta_path.read_text())
        fmt.print_info(
            f"🔍 {args.plugin} plugin ile {len(chunks)} chunk analiz ediliyor..."
        )

        result = registry.analyze_all(chunks)
        total = result.get("total_findings", 0)
        by_domain = result.get("by_domain", {})  # noqa: F841

        if args.json:
            fmt.print_json(result)  # type: ignore[attr-defined]
            return 0

        fmt.console.print("\n[bold cyan]🔍 Domain Analiz Sonuçları[/bold cyan]")
        fmt.console.print(f"  [dim]Plugin:[/dim] [bold]{args.plugin}[/bold]")
        fmt.console.print(f"  [dim]Toplam bulgu:[/dim] [bold]{total}[/bold]")

        findings = result.get("findings", {}).get(args.plugin, [])
        if not findings:
            return 0

        from rich.table import Table

        t = Table()
        t.add_column("Ciddiyet")
        t.add_column("Kural")
        t.add_column("Mesaj")
        t.add_column("Konum")
        for f in findings[:30]:
            sev = f.get("severity", "info")
            sev_color = {"error": "red", "warning": "yellow", "info": "cyan"}.get(
                sev, "white"
            )
            t.add_row(
                f"[{sev_color}]{sev}[/{sev_color}]",
                f.get("rule_id", ""),
                f.get("message", "")[:80],
                f.get("location", "")[:40],
            )
        fmt.console.print(t)
        if len(findings) > 30:
            fmt.print_info(
                f"({len(findings) - 30} bulgu daha... --json ile hepsini görün)"
            )

        return 0

    except Exception as e:
        fmt.print_error(f"Analiz hatası: {e}")
        return 1


def cmd_domain(args: "argparse.Namespace") -> int:
    """Domain plugin yönetimi ve analizi."""
    fmt = OutputFormatter()

    try:
        from domain_plugin import get_registry
    except ImportError as e:
        fmt.print_error(f"Modül yüklenemedi: {e}")
        return 1

    registry = get_registry()

    try:
        registry.discover(str(Path(__file__).parent.resolve()))
    except Exception as e:
        fmt.print_warning(f"Plugin keşfi sırasında hata (önemsiz): {e}")

    HANDLERS = {
        "list": _handle_list,
        "scan": _handle_scan,
        "enable": _handle_enable,
        "disable": _handle_disable,
    }

    action = args.action
    if action == "analyze":
        action = "scan"

    handler = HANDLERS.get(action)
    if handler:
        return handler(args, registry, fmt)

    return 0
