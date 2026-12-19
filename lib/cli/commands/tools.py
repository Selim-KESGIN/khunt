"""Code-RAG Pro — Araç komutlari (clones, dataflow, cfg, rules, owasp, resource, bug-scan)."""

import argparse
import json as _json
from typing import Any

from bug_scanner import BugScanner
from cfg_analyzer import CFGAnalyzer
from clone_detector import CloneDetector
from custom_rule_engine import CustomRuleEngine
from dataflow import DataFlowAnalyzer
from output_formatter import OutputFormatter
from owasp_scanner import OWASPScanner
from resource_analyzer import ResourceAnalyzer

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # clones
    p = subparsers.add_parser("clones", help="Klon kod tespiti")
    p.add_argument("--min-lines", type=int, default=3)
    p.add_argument("--json", action="store_true")
    p.add_argument("--type", choices=["type1", "type2", "semantic"], default="type1")
    p.add_argument("--threshold", type=float, default=0.85)
    p.add_argument("--limit", type=int, default=15)

    # dataflow
    p = subparsers.add_parser("dataflow", help="Veri akis analizi")
    p.add_argument("--file", "-f", default=None, help="Dosya yolu")
    p.add_argument("--code", "-c", default=None, help="Kod metni")
    p.add_argument("--json", action="store_true")

    # cfg
    p = subparsers.add_parser("cfg", help="Akilli CFG analizi")
    p.add_argument("--file", "-f", default=None, help="Dosya yolu")
    p.add_argument("--code", "-c", default=None, help="Kod metni")
    p.add_argument("--json", action="store_true")

    # rules
    p = subparsers.add_parser("rules", help="Ozel kural motoru")
    p.add_argument("target", nargs="?", default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("--load", "-l", default=None, help="Kural dosyasi yukle")
    p.add_argument("--list", action="store_true", help="Kurallari listele")
    p.add_argument("--scan", "-s", default=None, help="Dosya veya fonksiyon tara")
    p.add_argument("--limit", type=int, default=20, help="Sonuc limiti")

    # owasp
    p = subparsers.add_parser("owasp", help="OWASP güvenlik taraması")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("target", nargs="?", default=None)

    # resource
    p = subparsers.add_parser("resource", help="Kaynak analizi")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("--snapshot", action="store_true")
    p.add_argument("--monitor", type=float, default=0)

    # bug-scan
    p = subparsers.add_parser("bug-scan", help="Bug taraması")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--json", action="store_true")

    # lint
    p = subparsers.add_parser("lint", help="Flake8 + Mypy denetleme")
    p.add_argument("--file", default=None, help="Tek dosya denetle")
    p.add_argument("--dir", default=None, help="Tek dizin denetle")
    p.add_argument("--skip-flake8", action="store_true", help="Flake8 atla")
    p.add_argument("--skip-mypy", action="store_true", help="Mypy atla")
    p.add_argument("--fix", action="store_true", help="Otomatik düzelt (black + isort)")
    p.add_argument("--strict", action="store_true", help="Mypy strict mode")
    p.add_argument(
        "--max-line-length", type=int, default=120, help="Maks satır uzunluğu"
    )
    p.add_argument("--exclude", default=None, help="Hariç tutulan dizin/dosyalar")
    p.add_argument("--json", action="store_true")

    # bugs
    p = subparsers.add_parser("bugs", help="Bug taraması (kisa)")
    p.add_argument("target", nargs="?", default=None, help="Fonksiyon veya 'all'")
    p.add_argument("--json", action="store_true")

    # dashboard
    p = subparsers.add_parser("dashboard", help="Saglik paneli")
    p.add_argument("--json", action="store_true")

    # arch
    ap = subparsers.add_parser("arch", help="Mimari analiz")
    asp = ap.add_subparsers(dest="action")
    asp.add_parser("diagram")
    asp.add_parser("layers")
    dot = asp.add_parser("dot")
    dot.add_argument("--output", default="arch")
    cypher = asp.add_parser("cypher")
    cypher.add_argument("--output", default="arch")

    # graph
    gp = subparsers.add_parser("graph", help="Bagimlilik grafigi")
    gsp = gp.add_subparsers(dest="graph_command")
    im = gsp.add_parser("imports")
    im.add_argument("target", help="Modul veya dosya")
    ca = gsp.add_parser("calls")
    ca.add_argument("target", help="Fonksiyon")
    ca.add_argument("--depth", type=int, default=3)
    ti = gsp.add_parser("top_imports")
    ti.add_argument("--top_n", type=int, default=10)
    tc = gsp.add_parser("top_calls")
    tc.add_argument("--top_n", type=int, default=10)
    co = gsp.add_parser("coupling")
    co.add_argument("target", help="Dosya veya modul")

    # interpret
    p = subparsers.add_parser("interpret", help="AI yorumlayici")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("--output", "-o", default=None, help="Rapor cikti dosyasi")

    # repl
    p = subparsers.add_parser("repl", help="Interaktif shell")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("--exclude", default=None, help="Hariç tutulan dosyalar")


# ---------------------------------------------------------------------------
# Komut fonksiyonlari
# ---------------------------------------------------------------------------


def cmd_clones(args: argparse.Namespace) -> int:
    """Klon kod tespiti."""
    fmt = OutputFormatter()
    try:

        cd = CloneDetector()
        if not cd.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        clones = cd.detect(min_lines=args.min_lines)  # type: ignore[attr-defined]

        if args.json:

            print(_json.dumps(clones, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🔍 Klon Kod Tespiti ({len(clones)}):[/bold]")
            for c in clones[:15]:
                fmt.console.print(
                    f"  🟡 {c.get('file1', '?')}:{c.get('line1', '?')} ↔ "
                    f"{c.get('file2', '?')}:{c.get('line2', '?')} "
                    f"({c.get('similarity', '?'):.0%})"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_dataflow(args: argparse.Namespace) -> int:
    """Veri akis analizi."""
    fmt = OutputFormatter()
    try:

        da = DataFlowAnalyzer()
        if not da.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = da.analyze(args.target)  # type: ignore[func-returns-value]

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]📊 Dataflow: {args.target}[/bold]")
            for r in result.get("flows", result) if isinstance(result, dict) else result:  # type: ignore[attr-defined]
                fmt.console.print(
                    f"  → {r.get('source', '?')} → {r.get('sink', '?')} "
                    f"(risk: {r.get('risk', '?')})"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_cfg(args: argparse.Namespace) -> int:
    """Akilli CFG analizi."""
    fmt = OutputFormatter()
    try:

        ca = CFGAnalyzer()
        if not ca.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = ca.analyze(args.target)  # type: ignore[attr-defined]

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]📊 CFG: {args.target}[/bold]")
            fmt.console.print(
                f"  Nodes: {result.get('nodes', '?')} | Edges: {result.get('edges', '?')}"
            )
            for issue in result.get("issues", []):
                fmt.console.print(f"  🟡 {issue}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_rules(args: argparse.Namespace) -> int:
    """Ozel kural motoru."""
    fmt = OutputFormatter()
    try:

        cre = CustomRuleEngine()
        if not cre.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = cre.evaluate(args.target)  # type: ignore[attr-defined]

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]📐 Rules: {args.target}[/bold]")
            for r in (
                result.get("violations", result) if isinstance(result, dict) else result
            ):
                fmt.console.print(
                    f"  🟡 [{r.get('rule_id', '?')}] {r.get('message', str(r))[:100]}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_owasp(args: argparse.Namespace) -> int:
    """OWASP güvenlik taraması."""
    fmt = OutputFormatter()
    try:

        scanner = OWASPScanner()
        if not scanner.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = scanner.scan(args.file) if args.file else scanner.scan_all()  # type: ignore[attr-defined]

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]🛡️ OWASP Security Scan[/bold]")
            for r in (
                result.get("findings", result) if isinstance(result, dict) else result
            ):
                fmt.console.print(
                    f"  🔴 {r.get('file', '?')}:{r.get('line', '?')} — "
                    f"{r.get('vulnerability', r.get('message', ''))[:80]}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_resource(args: argparse.Namespace) -> int:
    """Kaynak analizi."""
    fmt = OutputFormatter()
    try:

        ra = ResourceAnalyzer()
        if not ra.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = ra.analyze(args.file) if args.file else ra.analyze_all()  # type: ignore[attr-defined]

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]📦 Resource Analysis[/bold]")
            for r in (
                result.get("issues", result) if isinstance(result, dict) else result
            ):
                fmt.console.print(
                    f"  🟡 {r.get('file', '?')}: {r.get('issue', r.get('message', ''))[:80]}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_bugscan(args: argparse.Namespace) -> int:
    """Bug taraması."""
    fmt = OutputFormatter()
    try:

        bs = BugScanner()
        if not bs.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result: list[dict[str, Any]] | dict[str, Any]
        if args.file:
            if not bs.file_in_metadata(args.file):
                fmt.print_error(
                    f"Hedef dosya metadata'da bulunamadi: {args.file} "
                    "(once 'kscan index <proje>' calistirin)"
                )
                return 1
            result = bs.scan_file(args.file)
        else:
            result = bs.summary()

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]🐛 Bug Scan[/bold]")
            items: list[dict[str, Any]]
            if isinstance(result, dict):
                items = result.get("top_bugs") or result.get("bugs") or []
            else:
                items = result
            for r in items:
                fmt.console.print(
                    f"  🐛 {r.get('location', r.get('file', '?'))} — "
                    f"{r.get('message', r.get('bug_type', ''))[:80]}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
