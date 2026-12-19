"""legal — Legal/compliance analysis command."""

import argparse
import json as _json
from pathlib import Path
from typing import Dict

from exceptions import validate_path
from output_formatter import OutputFormatter


def cmd_legal(args: "argparse.Namespace") -> int:
    """Hukuk/mevzuat analizörü (KVKK/GDPR/PII)."""
    fmt = OutputFormatter()

    try:
        from legal_analyzer import LegalAnalyzer
    except ImportError as e:
        fmt.print_error(f"Modül yüklenemedi: {e}")
        return 1

    analyzer = LegalAnalyzer()

    # Hedef metni belirle
    text = None
    target_desc = ""

    if args.code:
        text = args.code
        target_desc = "inline kod"
    elif args.scan:
        scan_path = validate_path(args.scan)
        if scan_path.is_file():
            text = scan_path.read_text(encoding="utf-8")
            target_desc = str(scan_path)
        elif scan_path.is_dir():
            # Dizindeki Python dosyalarını topla
            all_text = ""
            count = 0
            for py_file in scan_path.rglob("*.py"):
                all_text += (
                    py_file.read_text(encoding="utf-8", errors="ignore") + "\n\n"
                )
                count += 1
            text = all_text
            target_desc = f"{scan_path} ({count} dosya)"
        else:
            fmt.print_error(f"Dosya/dizin bulunamadı: {args.scan}")
            return 1
    elif args.compliance:
        # Metadata'dan tüm kodu tara
        try:
            from config import get_config

            meta_path = Path(get_config().index.metadata_path)
            if not meta_path.exists():
                fmt.print_error("Metadata bulunamadı. Önce indexleyin.")
                return 1
            chunks = _json.loads(meta_path.read_text())
            text = "\n\n".join(ch.get("text", "") for ch in chunks)
            target_desc = f"metadata ({len(chunks)} chunk)"
        except Exception as e:
            fmt.print_error(f"Metadata okunamadı: {e}")
            return 1
    else:
        # Varsayılan: metadata'dan tara
        try:
            from config import get_config

            meta_path = Path(get_config().index.metadata_path)
            if not meta_path.exists():
                fmt.print_error(
                    "Metadata bulunamadı. Önce indexleyin veya --scan/--code kullanın."
                )
                return 1
            chunks = _json.loads(meta_path.read_text())
            text = "\n\n".join(ch.get("text", "") for ch in chunks)
            target_desc = f"metadata ({len(chunks)} chunk)"
        except Exception as e:
            fmt.print_error(f"Metadata okunamadı: {e}")
            return 1

    fmt.print_info(f"🔍 Hukuk/Mevzuat taraması: {target_desc}")

    if args.compliance:
        # Uyumluluk raporu
        result = analyzer.analyze_mevzuat_compliance(text)

        if args.json:
            fmt.print_json(result)  # type: ignore[attr-defined]
            return 0

        score = result.get("compliance_score", 0)
        grade = result.get("grade", "?")
        sc_color = (
            "green"
            if score >= 90
            else "yellow" if score >= 70 else "orange" if score >= 50 else "red"
        )

        fmt.console.print("\n[bold cyan]🔒 KVKK/GDPR Uyumluluk Raporu[/bold cyan]")
        fmt.console.print(f"{'─' * 60}")
        fmt.console.print(f"  [dim]Hedef:[/dim] {target_desc}")
        fmt.console.print(
            f"  [dim]Uyumluluk skoru:[/dim] [bold {sc_color}]{score}/100[/bold] [dim](Not: {grade})[/dim]"
        )
        fmt.console.print(
            f"  [dim]Mevzuat atıfları:[/dim] {result.get('mevzuat_atif', 0)}"
        )
        fmt.console.print(
            f"  [dim]Mahkeme referansları:[/dim] {result.get('court_references', 0)}"
        )
        fmt.console.print(
            f"  [dim]PII sorunları:[/dim] {result.get('pii_issues', 0)} "
            f"[dim]({result.get('pii_errors', 0)} kritik)[/dim]"
        )
        fmt.console.print(f"\n  {result.get('summary', '')}")
        fmt.console.print(f"\n[dim]{'─' * 60}[/dim]")
        return 0

    # Normal analiz
    findings = analyzer.analyze(text, target_desc)

    if args.json:
        fmt.print_json(findings)  # type: ignore[attr-defined]
        return 0

    if not findings:
        fmt.print_success("✅ Hiç hukuk/mevzuat bulgusu bulunamadı.")
        return 0

    from rich.table import Table

    t = Table(title=f"🔒 Hukuk/Mevzuat Tarama Sonuçları ({target_desc})")
    t.add_column("Ciddiyet", justify="center")
    t.add_column("Kural")
    t.add_column("Mesaj")
    t.add_column("Konum")
    t.add_column("Öneri")

    for f in findings:
        sev = f.get("severity", "info")
        sev_color = {"error": "red", "warning": "yellow", "info": "cyan"}.get(
            sev, "white"
        )
        sev_icon = {"error": "🔴", "warning": "🟡", "info": "🔵"}.get(sev, "⚪")
        t.add_row(
            f"[{sev_color}]{sev_icon} {sev}[/{sev_color}]",
            f.get("rule_id", ""),
            f.get("message", "")[:70],
            f.get("location", "")[:30],
            f.get("suggestion", "")[:50],
        )

    fmt.console.print(t)

    # Özet
    sev_counts: Dict[str, int] = {}
    for f in findings:
        s = f.get("severity", "info")
        sev_counts[s] = sev_counts.get(s, 0) + 1

    fmt.console.print(
        f"\n[dim]Özet: {sum(sev_counts.values())} bulgu "
        + f"({sev_counts.get('error', 0)} hata, "
        f"{sev_counts.get('warning', 0)} uyarı, "
        f"{sev_counts.get('info', 0)} bilgi)[/dim]"
    )

    return 0
