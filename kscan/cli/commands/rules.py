"""rules — Custom rule engine command (E6: library mode).

Source priority: built-in (5) + ./data/rules/ library (YAML/JSON),
falling back to the starter library shipped inside the package,
+ --load (file or directory). Scan: a file OR a directory.
"""

import argparse
import json
from pathlib import Path

from custom_rule_engine import CustomRuleEngine
from exceptions import validate_path
from output_formatter import OutputFormatter

_SEV_ICON = {"error": "🔴", "warning": "🟡", "info": "ℹ️"}


def _load_engine(args: "argparse.Namespace") -> CustomRuleEngine:
    """built-in + library (./data/rules, else the packaged starter) + --load."""
    engine = CustomRuleEngine()
    engine.load_builtin()
    user_lib = Path("./data/rules")
    # the user library wins when present; otherwise fall back to the starter
    # library shipped inside the package (no warning noise for installs)
    if not user_lib.is_dir() or engine.load_dir(str(user_lib)) == 0:
        import kscan

        engine.load_dir(str(Path(kscan.__file__).parent / "rules"))
    if getattr(args, "load", None):
        p = validate_path(args.load)
        if p.is_dir():
            engine.load_dir(str(p))
        elif p.exists():
            if not engine.load_file(str(p)):
                raise RuntimeError(f"rule file could not be loaded: {args.load}")
        else:
            raise RuntimeError(f"rule file/directory not found: {args.load}")
    return engine


def cmd_rules(args: "argparse.Namespace") -> int:
    """Custom YAML/JSON rule engine (library + built-in)."""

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
                sev = _SEV_ICON.get(r.severity, "•")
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

        fmt.print_warning("usage: rules --scan <file|dir> | rules --list | rules --load <file|dir>")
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
        sev = _SEV_ICON.get(v.get("severity", ""), "•")
        fmt.console.print(
            f"  {sev} [{v.get('rule_id', '?')}] {v.get('location', '?')} — " f"{str(v.get('message', ''))[:100]}"
        )
    if len(findings) > limit:
        fmt.console.print(f"  [dim]... +{len(findings) - limit} more (limit {limit})[/dim]")
    return 0
