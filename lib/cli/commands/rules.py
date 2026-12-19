"""rules — Custom rule engine command (E6: kitaplik modu).

Kaynak onceligi: built-in (5) + ./data/rules/ kitapligi (YAML/JSON)
+ --load (dosya veya dizin). Tarama: dosya VEYA dizin.
"""

import argparse
import json

from custom_rule_engine import CustomRuleEngine
from exceptions import validate_path
from output_formatter import OutputFormatter

_SEV_IKON = {"error": "🔴", "warning": "🟡", "info": "ℹ️"}


def _load_engine(args: "argparse.Namespace") -> CustomRuleEngine:
    """built-in + kitaplik (./data/rules) + --load (dosya/dizin)."""
    engine = CustomRuleEngine()
    engine.load_builtin()
    engine.load_dir("./data/rules")  # kitaplik yoksa 0 doner (sessiz)
    if getattr(args, "load", None):
        p = validate_path(args.load)
        if p.is_dir():
            engine.load_dir(str(p))
        elif p.exists():
            if not engine.load_file(str(p)):
                raise RuntimeError(f"Kural dosyasi yuklenemedi: {args.load}")
        else:
            raise RuntimeError(f"Kural dosyasi/dizini bulunamadi: {args.load}")
    return engine


def cmd_rules(args: "argparse.Namespace") -> int:
    """Ozel YAML/JSON kural motoru (kitaplik + built-in)."""

    fmt = OutputFormatter()
    try:
        engine = _load_engine(args)
    except (ImportError, RuntimeError) as e:
        fmt.print_error(str(e))
        return 1

    try:
        if args.load and not (args.list or args.scan):
            fmt.print_success(f"Kurallar yuklendi (toplam: {len(engine._rules)})")
            return 0

        if args.list:
            fmt.console.print(f"\n[bold]📋 Kurallar ({len(engine._rules)}):[/bold]")
            for r in engine._rules:
                sev = _SEV_IKON.get(r.severity, "•")
                desc = (r.message or r.rule_id)[:80]
                fmt.console.print(
                    f"  {sev} [cyan]{r.rule_id}[/cyan] ({r.rule_type}) — {desc}"
                )
            return 0

        if args.scan:
            hedef = validate_path(args.scan)
            if hedef.is_dir():
                dosyalar = sorted(hedef.rglob("*.py"))
            elif hedef.exists():
                dosyalar = [hedef]
            else:
                # Inline kod metni (eski davranis)
                metin = args.scan
                bulgular = engine.scan(metin, file_path="<inline>")
                return _print_bulgular(fmt, bulgular, args)
            bulgular = []
            for dosya in dosyalar:
                try:
                    metin = dosya.read_text(encoding="utf-8", errors="replace")
                except OSError as e:
                    fmt.print_warning(f"okunamadi: {dosya} ({e})")
                    continue
                bulgular.extend(engine.scan(metin, file_path=str(dosya)))
            return _print_bulgular(fmt, bulgular, args)

        fmt.print_warning(
            "Kullanim: rules --scan <dosya|dizin> | rules --list | rules --load <dosya|dizin>"
        )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def _print_bulgular(
    fmt: OutputFormatter, bulgular: list, args: "argparse.Namespace"
) -> int:
    """Bulgulari goster (limit'li) + ozet; --json ise JSON dumper."""
    if getattr(args, "json", False):
        print(json.dumps(bulgular, indent=2, ensure_ascii=False))
        return 0
    fmt.console.print(f"\n[bold]🔍 Tarama: {len(bulgular)} ihlal[/bold]")
    limit = args.limit or 20
    for v in bulgular[:limit]:
        sev = _SEV_IKON.get(v.get("severity", ""), "•")
        fmt.console.print(
            f"  {sev} [{v.get('rule_id', '?')}] {v.get('location', '?')} — "
            f"{str(v.get('message', ''))[:100]}"
        )
    if len(bulgular) > limit:
        fmt.console.print(
            f"  [dim]... +{len(bulgular) - limit} daha (limit {limit})[/dim]"
        )
    return 0
