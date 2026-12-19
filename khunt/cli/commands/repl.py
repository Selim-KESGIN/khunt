"""repl — Interactive Code-RAG shell command."""

import argparse
import json as _json
from pathlib import Path
from typing import Any, Callable, Dict


def _cmd_help(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    fmt.console.print("""[dim]Komutlar:[/dim]
  [cyan]search <query>[/cyan]       - Kodda search (hibrit)
  [cyan]ask <question>[/cyan]           - ask questions with RAG + LLM
  [cyan]bugs[/cyan]                  - Bug scan
  [cyan]review <function>[/cyan]    - Code review
  [cyan]predict[/cyan]               - Risk tahmini
  [cyan]legal[/cyan]                 - legal/regulatory scan
  [cyan]legal --compliance[/cyan]    - KVKK/GDPR uyumluluk
  [cyan]domain list[/cyan]           - Domain plugin'leri listele
  [cyan]domain scan <plugin>[/cyan]  - scan with a domain plugin
  [cyan]stats[/cyan]                 - İndeks istatistikleri
  [cyan]help[/cyan]                  - show this message
  [cyan]exit[/cyan] / [cyan]q[/cyan]             - Quit""")
    return True


def _cmd_search(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    if not arg:
        fmt.print_error("Search query required: search <query>")
        return True
    results, method, elapsed = engine.search(arg, top_k=10)
    fmt.print_search_results(results, method=method, elapsed_ms=elapsed)
    return True


def _cmd_ask(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    if not arg:
        fmt.print_error("Question required: ask <question>")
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

            t = Table(title="🐛 Bug Scan")
            t.add_column("Ciddiyet")
            t.add_column("Rule")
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
            fmt.print_success("✅ no bugs found.")
    except Exception as e:
        fmt.print_error(f"bug scan error: {e}")
    return True


def _cmd_review(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    if not arg:
        fmt.print_error("function name required: review <function>")
        return True
    try:
        from reviewer import CodeReviewer

        r = CodeReviewer()
        r.load()
        report = r.review_function(arg)
        fmt.print_review_report(report)  # type: ignore[attr-defined]
    except Exception as e:
        fmt.print_error(f"review error: {e}")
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
                    else ("🟠 High" if risk >= 0.6 else "🟡 Medium" if risk >= 0.4 else "🟢 Low")
                )
                fmt.console.print(f"  {i}. [bold]{func}[/bold] — {risk:.0%} {risk_label}")
        else:
            fmt.print_info("no risk data found.")
    except Exception as e:
        fmt.print_error(f"predict error: {e}")
    return True


def _cmd_legal(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    compliance = "--compliance" in user_input
    try:
        from legal_analyzer import LegalAnalyzer

        analyzer = LegalAnalyzer()
        from config import get_config

        meta_path = Path(get_config().index.metadata_path)
        if not meta_path.exists():
            fmt.print_error("metadata not found.")
            return True
        chunks = _json.loads(meta_path.read_text())
        text = "\n\n".join(ch.get("text", "") for ch in chunks)

        if compliance:
            result = analyzer.analyze_mevzuat_compliance(text)  # type: ignore[assignment]
            score = result.get("compliance_score", 0)  # type: ignore[attr-defined]
            grade = result.get("grade", "?")  # type: ignore[attr-defined]
            fmt.console.print("\n[bold cyan]🔒 KVKK/GDPR Uyumluluk[/bold cyan]")
            fmt.console.print(f"  Score: [bold]{score}/100[/bold] (Not: {grade})")
            fmt.console.print(f"  {result.get('summary', '')}")  # type: ignore[attr-defined]
        else:
            findings = analyzer.analyze(text, "repl")
            if findings:
                fmt.console.print(f"\n[bold cyan]🔒 Legal Scan ({len(findings)} finding)[/bold cyan]")
                for f in findings[:10]:
                    sev = f.get("severity", "info")
                    fmt.console.print(f"  [{sev}] {f.get('message', '')[:80]}")
            else:
                fmt.print_success("✅ no legal findings.")
    except Exception as e:
        fmt.print_error(f"legal error: {e}")
    return True


def _handle_domain_subcommands(sub_cmd: str, sub_arg: str, fmt: Any, registry: Any) -> None:
    if sub_cmd == "list":
        plugins = registry.list_plugins()
        if plugins:
            fmt.console.print("\n[bold cyan]🔌 Domain Plugins[/bold cyan]")
            for p in plugins:
                status = "✅" if p["enabled"] else "❌"
                fmt.console.print(f"  {status} [bold]{p['domain']}[/bold] — {p['name']}")
        else:
            fmt.print_info("plugin not found.")

    elif sub_cmd == "scan":
        if not sub_arg:
            fmt.print_error("plugin name required: domain scan <plugin>")
            return
        registry.enable(sub_arg)
        from config import get_config

        meta_path = Path(get_config().index.metadata_path)
        if not meta_path.exists():
            fmt.print_error("metadata not found.")
            return
        chunks = _json.loads(meta_path.read_text())
        result = registry.analyze_all(chunks)  # type: ignore[assignment]
        total = result.get("total_findings", 0)  # type: ignore[attr-defined]
        fmt.console.print(f"\n[bold cyan]🔍 {sub_arg} Scan ({total} finding)[/bold cyan]")
        findings = result.get("findings", {}).get(sub_arg, [])  # type: ignore[attr-defined]
        for f in findings[:10]:
            fmt.console.print(f"  [{f.get('severity', 'info')}] {f.get('message', '')[:80]}")

    elif sub_cmd == "enable":
        if not sub_arg:
            fmt.print_error("plugin name required: domain enable <plugin>")
            return
        registry.enable(sub_arg)
        fmt.print_success(f"✅ {sub_arg} enabled.")

    elif sub_cmd == "disable":
        if not sub_arg:
            fmt.print_error("plugin name required: domain disable <plugin>")
            return
        registry.disable(sub_arg)
        fmt.print_success(f"✅ {sub_arg} disabled.")

    else:
        fmt.print_info("domain commands: list, scan <plugin>, enable <plugin>, disable <plugin>")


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
        fmt.print_error(f"domain error: {e}")
    return True


def _cmd_stats(arg: str, user_input: str, fmt: Any, engine: Any) -> bool:
    try:
        result = engine.stats()  # type: ignore[assignment]
        fmt.print_index_stats(result)  # type: ignore[arg-type]
    except Exception as e:
        fmt.print_error(f"stats error: {e}")
    return True


def cmd_repl(args: "argparse.Namespace") -> int:
    """Interaktif Code-RAG shell."""
    from output_formatter import OutputFormatter

    fmt = OutputFormatter()

    fmt.console.print("\n[bold cyan]╔══════════════════════════════════════════════════╗[/bold cyan]")
    fmt.console.print("[bold cyan]║   🔍 Code-RAG Pro — Interaktif Shell[/bold cyan]")
    fmt.console.print("[bold cyan]╚══════════════════════════════════════════════════╝[/bold cyan]")
    fmt.console.print("[dim]  Komutlar: search, ask, bugs, review, predict, legal, domain, exit[/dim]")
    fmt.console.print("[dim]  Example: search 'authentication' or ask 'what does this code do?'[/dim]\n")

    try:
        from rag_engine import RAGEngine

        engine = RAGEngine()
    except Exception as e:
        fmt.print_error(f"could not start RAGEngine: {e}")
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
                fmt.console.print("\n[dim]Goodbye![/dim]")
                break

            if not user_input:
                continue

            parts = user_input.split(None, 1)
            cmd = parts[0].lower()
            arg = parts[1] if len(parts) > 1 else ""

            if cmd in ("exit", "quit", "q"):
                fmt.console.print("[dim]Goodbye![/dim]")
                break

            handler = handlers.get(cmd)
            if handler:
                handler(arg, user_input, fmt, engine)
            else:
                fmt.print_error(f"unknown command: {cmd}. type 'help'.")

    finally:
        engine.close()

    return 0
