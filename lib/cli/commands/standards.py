"""standards — Coding standards compliance command."""

import argparse
from typing import Any, Dict

from output_formatter import OutputFormatter


def cmd_standards(args: "argparse.Namespace") -> int:
    """Kodlama standartlari uygunluk kontrolu (19. analizör)."""
    fmt = OutputFormatter()
    from standards_checker import StandardsChecker

    checker = StandardsChecker()
    violations = checker.check_all()

    # Kural filtresi
    if args.rules:
        rule_ids = {r.strip() for r in args.rules.split(",")}
        violations = [v for v in violations if v.rule_id in rule_ids]

    # DEVIATION filtreleme
    if not args.no_deviation:
        violations = [v for v in violations if not v.deviation]

    summary = checker.summary()

    # JSON çıktı
    if args.json:
        import json as _json

        result = {
            "summary": {k: v for k, v in summary.items() if k != "top_violations"},
            "violations": [
                {
                    "rule_id": v.rule_id,
                    "rule_name": v.rule_name,
                    "severity": v.severity,
                    "file": v.file,
                    "function": v.function,
                    "line": v.line,
                    "message": v.message,
                    "suggestion": v.suggestion,
                    "deviation": v.deviation,
                }
                for v in violations
            ],
        }
        print(_json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    # Rich çıktı
    icon_map: Dict[str, str] = {"FAIL": "🔴", "WARN": "🟡", "INFO": "ℹ️"}

    fmt.console.print("\n[bold]📐 Coding Rules Compliance Report[/bold]")
    fmt.console.print(
        f"  Taranan kural: {summary['total_rules_checked']} | "
        f"Toplam ihlal: {summary['total_violations']}"
    )
    fmt.console.print(
        f"  Skor: [{_score_color(summary['score'])}]"
        f"{summary['score']}/100 ({summary['grade']})"
        f"[/{_score_color(summary['score'])}]"
    )

    # Kategori bazlı özet
    ai_violations = [v for v in violations if v.rule_id.startswith("CODING-")]
    test_violations = [v for v in violations if v.rule_id.startswith("TEST-")]
    sec_violations = [v for v in violations if v.rule_id.startswith("SEC-")]
    review_violations = [v for v in violations if v.rule_id.startswith("REVIEW-")]
    dev_violations = [v for v in violations if v.rule_id.startswith("DEVIATION-")]

    fmt.console.print(
        f"\n[bold]AI Coding Standards[/bold]  ({len(ai_violations)} ihlal)"
    )
    for group in _group_by_id(ai_violations):
        icon = icon_map.get(group["severity"], "  ")
        fmt.console.print(
            f"  {icon} {group['id']} {group['name']:30s} {group['count']:>4} ihlal"
        )

    if test_violations:
        fmt.console.print(
            f"\n[bold]Test Standards[/bold]  ({len(test_violations)} ihlal)"
        )
        for group in _group_by_id(test_violations):
            icon = icon_map.get(group["severity"], "  ")
            fmt.console.print(
                f"  {icon} {group['id']} {group['name']:30s} {group['count']:>4} ihlal"
            )

    if sec_violations:
        fmt.console.print(f"\n[bold]Security[/bold]  ({len(sec_violations)} ihlal)")
        for group in _group_by_id(sec_violations):
            icon = icon_map.get(group["severity"], "  ")
            fmt.console.print(
                f"  {icon} {group['id']} {group['name']:30s} {group['count']:>4} ihlal"
            )

    if review_violations:
        fmt.console.print(
            f"\n[bold]Review Protocol[/bold]  ({len(review_violations)} ihlal)"
        )
        for group in _group_by_id(review_violations):
            icon = icon_map.get(group["severity"], "  ")
            fmt.console.print(
                f"  {icon} {group['id']} {group['name']:30s} {group['count']:>4} ihlal"
            )

    if dev_violations:
        fmt.console.print(
            f"\n[bold]Deviation Process[/bold]  ({len(dev_violations)} ihlal)"
        )
        for group in _group_by_id(dev_violations):
            icon = icon_map.get(group["severity"], "  ")
            fmt.console.print(
                f"  {icon} {group['id']} {group['name']:30s} {group['count']:>4} ihlal"
            )

    # Detaylı çıktı
    DISPLAY_LIMIT = args.limit if args.limit and args.limit > 0 else len(violations)
    if args.detail and violations:
        display_count = min(DISPLAY_LIMIT, len(violations))
        label = (
            f"Detaylı İhlal Listesi (toplam {len(violations)})"
            if DISPLAY_LIMIT >= len(violations)
            else f"Detaylı İhlal Listesi (ilk {display_count} / {len(violations)})"
        )
        fmt.console.print(f"\n[bold]🔽 {label}:[/bold]")
        for i, v in enumerate(violations[:display_count], 1):
            icon = icon_map.get(v.severity, "  ")
            location = f"{v.file}:{v.line}"
            if v.function:
                location += f" func {v.function}()"
            fmt.console.print(f"  [{i}] {icon} [{v.rule_id}] {v.message}")
            fmt.console.print(f"      [dim]{location}[/dim]")
            if v.suggestion:
                fmt.console.print(f"      [dim]→ {v.suggestion}[/dim]")
            if v.deviation:
                fmt.console.print("      [green]✓ DEVIATION onaylı[/green]")

    return 0


def _score_color(score: int) -> str:
    """Skor rengini döner."""
    if score >= 90:
        return "green"
    elif score >= 75:
        return "yellow"
    elif score >= 50:
        return "orange1"
    return "red"


def _group_by_id(violations: list[Any]) -> list[Dict[str, Any]]:
    """İhlalleri rule_id'ye göre gruplar, özet döner."""
    groups: dict[str, Any] = {}
    for v in violations:
        if v.rule_id not in groups:
            groups[v.rule_id] = {
                "id": v.rule_id,
                "name": v.rule_name,
                "severity": v.severity,
                "count": 0,
            }
        groups[v.rule_id]["count"] += 1
    return sorted(
        groups.values(),
        key=lambda g: (
            0 if g["severity"] == "FAIL" else 1 if g["severity"] == "WARN" else 2,
            g["id"],
        ),
    )
