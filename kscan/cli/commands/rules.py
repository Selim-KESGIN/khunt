"""rules — Custom rule engine command (E6: kitaplik modu).

Source priority: built-in (5) + ./data/rules/ kitapligi (YAML/JSON)
+ --load (file or directory). Scan: a file OR a directory.
"""

import argparse
import json

from custom_rule_engine import CustomRuleEngine
from exceptions import validate_path
from output_formatter import OutputFormatter

_SEV_IKON = {"error": "🔴", "warning": "🟡", "info": "ℹ️"}


def _load_engine(args: "argparse.Namespace") -> CustomRuleEngine:
    """built-in + kitaplik (./data/rules) + --load (file/dizin)."""
    engine = CustomRuleEngine()
    engine.load_builtin()
    engine.load_dir("./data/rules")  # returns 0 when the library is missing (silent)
    if getattr(args, "load", None):
        p = validate_path(args.load)
        if p.is_dir():
            engine.load_dir(str(p))
        elif p.exists():
            if not engine.load_file(str(p)):
                raise RuntimeError(f"Rule dosyasi could not be loaded: {args.load}")
        else:
            raise RuntimeError(f"Rule dosyasi/dizini bulunamadi: {args.load}")
    return engine


def cmd_rules(args: "argparse.Namespace") -> int:
    """Ozel YAML/JSON rule motoru (kitaplik + built-in)."""

    fmt = OutputFormatter()
    try:
        engine = _load_engine(args)
    except (ImportError, RuntimeError) as e:
        fmt.print_error(str(e))
        return 1

    try:
        if args.load and not (args.list or args.scan):
            fmt.print_success(f"Rules yuklendi (toplam: {len(engine._rules)})")
            return 0

        if args.list:
            fmt.console.print(f"\n[bold]📋 Rules ({len(engine._rules)}):[/bold]")
            for r in engine._rules:
                sev = _SEV_IKON.get(r.severity, "•")
                desc = (r.message or r.rule_id)[:80]
                fmt.console.print(f"  {sev} [cyan]{r.rule_id}[/cyan] ({r.rule_type}) — {desc}")
            return 0

        if args.scan:
            target = validate_path(args.scan)
            if target.is_dir():
                files = sorted(target.rglob("*.py"))
            elif target.exists():
                files = [target]
            else:
                # Inline kod metni (old davranis)
                metin = args.scan
                findings = engine.scan(metin, file_path="<inline>")
                return _print_bulgular(fmt, findings, args)
            findings = []
            for file in files:
                try:
                    metin = file.read_text(encoding="utf-8", errors="replace")
                except OSError as e:
                    fmt.print_warning(f"okunamadi: {file} ({e})")
                    continue
                findings.extend(engine.scan(metin, file_path=str(file)))
            return _print_bulgular(fmt, findings, args)

        fmt.print_warning("Usage: rules --scan <file|dizin> | rules --list | rules --load <file|dizin>")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def _print_bulgular(fmt: OutputFormatter, findings: list, args: "argparse.Namespace") -> int:
    """Show findings (limited) + summary; dumps JSON with --json."""
    if getattr(args, "json", False):
        print(json.dumps(findings, indent=2, ensure_ascii=False))
        return 0
    fmt.console.print(f"\n[bold]🔍 Scan: {len(findings)} ihlal[/bold]")
    limit = args.limit or 20
    for v in findings[:limit]:
        sev = _SEV_IKON.get(v.get("severity", ""), "•")
        fmt.console.print(
            f"  {sev} [{v.get('rule_id', '?')}] {v.get('location', '?')} — " f"{str(v.get('message', ''))[:100]}"
        )
    if len(findings) > limit:
        fmt.console.print(f"  [dim]... +{len(findings) - limit} more (limit {limit})[/dim]")
    return 0
