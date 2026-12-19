"""repl — Interactive Code-RAG shell command."""

import argparse
import json as _json
from pathlib import Path
from typing import Any, Callable, Dict


def _cmd_help(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    fmt.console.print("""[dim]Komutlar:[/dim]
  [cyan]search <sorgu>[/cyan]       - Kodda arama (hibrit)
  [cyan]ask <soru>[/cyan]           - RAG + LLM ile soru sorma
  [cyan]bugs[/cyan]                  - Bug taraması
  [cyan]review <fonksiyon>[/cyan]    - Kod incelemesi
  [cyan]predict[/cyan]               - Risk tahmini
  [cyan]legal[/cyan]                 - Hukuk/mevzuat taraması
  [cyan]legal --compliance[/cyan]    - KVKK/GDPR uyumluluk
  [cyan]domain list[/cyan]           - Domain plugin'leri listele
  [cyan]domain scan <plugin>[/cyan]  - Domain plugin ile tarama
  [cyan]stats[/cyan]                 - İndeks istatistikleri
  [cyan]help[/cyan]                  - Bu mesajı göster
  [cyan]exit[/cyan] / [cyan]q[/cyan]             - Çıkış""")
    return True


def _cmd_search(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    if not arg:
        fmt.print_error("Arama sorgusu gerekli: search <sorgu>")
        return True
    results, method, elapsed = engine.search(arg, top_k=10)
    fmt.print_search_results(results, method=method, elapsed_ms=elapsed)
    return True


def _cmd_ask(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    if not arg:
        fmt.print_error("Soru gerekli: ask <soru>")
        return True
    result = engine.ask(arg, top_k=8)
    fmt.console.print(result)
    return True


def _cmd_bugs(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    try:
        from bug_scanner import BugScanner

        bs = BugScanner()
        bs.load()
        bugs = bs.scan()
        if bugs:
            from rich.table import Table

            t = Table(title="🐛 Bug Taraması")
            t.add_column("Ciddiyet")
            t.add_column("Kural")
            t.add_column("Mesaj")
            t.add_column("Konum")
            for b in bugs[:15]:
                sev = b.get("severity", "info")
                t.add_row(
                    f"[{'red' if sev == 'error' else 'yellow' if sev == 'warning' else 'cyan'}]"
                    f"{sev}"
                    f"[/{'red' if sev == 'error' else 'yellow' if sev == 'warning' else 'cyan'}]",
                    b.get("rule_id", ""),
                    b.get("message", "")[:60],
                    b.get("location", "")[:30],
                )
            fmt.console.print(t)
        else:
            fmt.print_success("✅ Bug bulunamadı.")
    except Exception as e:
        fmt.print_error(f"Bug taraması hatası: {e}")
    return True


def _cmd_review(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    if not arg:
        fmt.print_error("Fonksiyon adı gerekli: review <fonksiyon>")
        return True
    try:
        from reviewer import CodeReviewer

        r = CodeReviewer()
        r.load()
        report = r.review_function(arg)
        fmt.print_review_report(report)  # type: ignore[attr-defined]
    except Exception as e:
        fmt.print_error(f"Review hatası: {e}")
    return True


def _cmd_predict(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    try:
        from predictor import RiskPredictor

        rp = RiskPredictor()
        rp.load()
        top = rp.top_risks(10)
        if top:
            fmt.console.print("\n[bold cyan]🔮 Risk Tahmini — Top 10[/bold cyan]")
            for i, item in enumerate(top, 1):
                func = item.get("function", "?")
                risk = item.get("risk_score", 0)
                risk_label = (
                    "🔴 Kritik"
                    if risk >= 0.8
                    else (
                        "🟠 Yüksek"
                        if risk >= 0.6
                        else "🟡 Orta" if risk >= 0.4 else "🟢 Düşük"
                    )
                )
                fmt.console.print(
                    f"  {i}. [bold]{func}[/bold] — {risk:.0%} {risk_label}"
                )
        else:
            fmt.print_info("Risk verisi bulunamadı.")
    except Exception as e:
        fmt.print_error(f"Predict hatası: {e}")
    return True


def _cmd_legal(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    compliance = "--compliance" in user_input
    try:
        from legal_analyzer import LegalAnalyzer

        analyzer = LegalAnalyzer()
        from config import get_config

        meta_path = Path(get_config().index.metadata_path)
        if not meta_path.exists():
            fmt.print_error("Metadata bulunamadı.")
            return True
        chunks = _json.loads(meta_path.read_text())
        text = "\n\n".join(ch.get("text", "") for ch in chunks)

        if compliance:
            result = analyzer.analyze_mevzuat_compliance(text)  # type: ignore[assignment]
            score = result.get("compliance_score", 0)  # type: ignore[attr-defined]
            grade = result.get("grade", "?")  # type: ignore[attr-defined]
            fmt.console.print("\n[bold cyan]🔒 KVKK/GDPR Uyumluluk[/bold cyan]")
            fmt.console.print(f"  Skor: [bold]{score}/100[/bold] (Not: {grade})")
            fmt.console.print(f"  {result.get('summary', '')}")  # type: ignore[attr-defined]
        else:
            findings = analyzer.analyze(text, "repl")
            if findings:
                fmt.console.print(
                    f"\n[bold cyan]🔒 Legal Tarama ({len(findings)} bulgu)[/bold cyan]"
                )
                for f in findings[:10]:
                    sev = f.get("severity", "info")
                    fmt.console.print(f"  [{sev}] {f.get('message', '')[:80]}")
            else:
                fmt.print_success("✅ Legal bulgu bulunamadı.")
    except Exception as e:
        fmt.print_error(f"Legal hatası: {e}")
    return True


def _handle_domain_subcommands(
    sub_cmd: str, sub_arg: str, fmt: Any, registry: Any
) -> None:
    if sub_cmd == "list":
        plugins = registry.list_plugins()
        if plugins:
            fmt.console.print("\n[bold cyan]🔌 Domain Plugins[/bold cyan]")
            for p in plugins:
                status = "✅" if p["enabled"] else "❌"
                fmt.console.print(
                    f"  {status} [bold]{p['domain']}[/bold] — {p['name']}"
                )
        else:
            fmt.print_info("Plugin bulunamadı.")

    elif sub_cmd == "scan":
        if not sub_arg:
            fmt.print_error("Plugin adı gerekli: domain scan <plugin>")
            return
        registry.enable(sub_arg)
        from config import get_config

        meta_path = Path(get_config().index.metadata_path)
        if not meta_path.exists():
            fmt.print_error("Metadata bulunamadı.")
            return
        chunks = _json.loads(meta_path.read_text())
        result = registry.analyze_all(chunks)  # type: ignore[assignment]
        total = result.get("total_findings", 0)  # type: ignore[attr-defined]
        fmt.console.print(
            f"\n[bold cyan]🔍 {sub_arg} Tarama ({total} bulgu)[/bold cyan]"
        )
        findings = result.get("findings", {}).get(sub_arg, [])  # type: ignore[attr-defined]
        for f in findings[:10]:
            fmt.console.print(
                f"  [{f.get('severity', 'info')}] {f.get('message', '')[:80]}"
            )

    elif sub_cmd == "enable":
        if not sub_arg:
            fmt.print_error("Plugin adı gerekli: domain enable <plugin>")
            return
        registry.enable(sub_arg)
        fmt.print_success(f"✅ {sub_arg} etkinleştirildi.")

    elif sub_cmd == "disable":
        if not sub_arg:
            fmt.print_error("Plugin adı gerekli: domain disable <plugin>")
            return
        registry.disable(sub_arg)
        fmt.print_success(f"✅ {sub_arg} devre dışı.")

    else:
        fmt.print_info(
            "domain komutları: list, scan <plugin>, enable <plugin>, disable <plugin>"
        )


def _cmd_domain(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    sub_parts = arg.split(None, 1)
    sub_cmd = sub_parts[0] if sub_parts else "list"
    sub_arg = sub_parts[1] if len(sub_parts) > 1 else ""

    try:
        from domain_plugin import get_registry

        registry = get_registry()
        registry.discover(str(Path(__file__).parent.resolve()))

        _handle_domain_subcommands(sub_cmd, sub_arg, fmt, registry)

    except Exception as e:
        fmt.print_error(f"Domain hatası: {e}")
    return True


def _cmd_stats(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    try:
        result = engine.stats()  # type: ignore[assignment]
        fmt.print_index_stats(result)  # type: ignore[arg-type]
    except Exception as e:
        fmt.print_error(f"Stats hatası: {e}")
    return True


def cmd_repl(args: "argparse.Namespace") -> int:
    """Interaktif Code-RAG shell."""
    from output_formatter import OutputFormatter

    fmt = OutputFormatter()

    fmt.console.print(
        "\n[bold cyan]╔══════════════════════════════════════════════════╗[/bold cyan]"
    )
    fmt.console.print("[bold cyan]║   🔍 Code-RAG Pro — Interaktif Shell[/bold cyan]")
    fmt.console.print(
        "[bold cyan]╚══════════════════════════════════════════════════╝[/bold cyan]"
    )
    fmt.console.print(
        "[dim]  Komutlar: search, ask, bugs, review, predict, legal, domain, exit[/dim]"
    )
    fmt.console.print(
        "[dim]  Örnek: search 'authentication' veya ask 'bu kod ne yapıyor?'[/dim]\n"
    )

    try:
        from rag_engine import RAGEngine

        engine = RAGEngine()
    except Exception as e:
        fmt.print_error(f"RAGEngine başlatılamadı: {e}")
        return 1

    handlers: Dict[str, Callable[[str, str, Any, Any], bool]] = {
        "help": _cmd_help,
        "search": _cmd_search,
        "ask": _cmd_ask,
        "bugs": _cmd_bugs,
        "review": _cmd_review,
        "predict": _cmd_predict,
        "legal": _cmd_legal,
        "domain": _cmd_domain,
        "stats": _cmd_stats,
    }

    try:
        while True:
            try:
                user_input = input("[bold cyan]code-rag>[/bold cyan] ").strip()
            except (EOFError, KeyboardInterrupt):
                fmt.console.print("\n[dim]Güle güle![/dim]")
                break

            if not user_input:
                continue

            parts = user_input.split(None, 1)
            cmd = parts[0].lower()
            arg = parts[1] if len(parts) > 1 else ""

            if cmd in ("exit", "quit", "q"):
                fmt.console.print("[dim]Güle güle![/dim]")
                break

            handler = handlers.get(cmd)
            if handler:
                handler(arg, user_input, fmt, engine)
            else:
                fmt.print_error(f"Bilinmeyen komut: {cmd}. 'help' yazın.")

    finally:
        engine.close()

    return 0
