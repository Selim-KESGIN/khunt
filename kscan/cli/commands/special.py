"""Code-RAG Pro — Ozel komutlar.

Kapsam: xref, depgraph, legal, testgen, refactor, self-perfect,
self-consistency, architect, advisor, benchmark.
"""

import argparse
import json as _json
from typing import Any

from advisor import ProactiveAdvisor
from architect import ArchitectureAnalyzer
from benchmark import BenchmarkRunner
from depgraph import DepGraph
from legal_analyzer import LegalAnalyzer
from llm_client import LLMClient
from output_formatter import OutputFormatter
from refactor import RefactorEngine
from self_consistency import SelfConsistentRefactor
from self_perfect import CodeReviewer
from testgen import TestGenerator
from xref import CrossReference

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # xref
    xp = subparsers.add_parser("xref", help="Cross-reference")
    xsp = xp.add_subparsers(dest="xref_command")
    xsp.add_parser("who_calls")
    xsp.add_parser("who_imports")
    xsp.add_parser("where_defined")
    xsp.add_parser("class")
    xsp.add_parser("similar")
    cg = xsp.add_parser("call_graph")
    cg.add_argument("--depth", type=int, default=2)
    for xs in xsp.choices.values():
        xs.add_argument("target", help="Function or file")

    # depgraph
    p = subparsers.add_parser("depgraph", help="Dependency graph")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--max-depth", type=int, default=3)
    p.add_argument("--json", action="store_true")

    # legal
    p = subparsers.add_parser("legal", help="License/compliance analysis")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--code", default=None, help="Inline code text")
    p.add_argument("--scan", default=None, help="Scan file/directory")
    p.add_argument("--compliance", action="store_true", help="KVKK/GDPR compliance report")
    p.add_argument("--json", action="store_true")

    # testgen
    p = subparsers.add_parser("testgen", help="Test generator")
    p.add_argument("target", nargs="?", default=None, help="Function or 'all'")
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--output", "-o", default=None, help="Output directory")

    # refactor
    p = subparsers.add_parser("refactor", help="Refactoring suggestions")
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--target", nargs="?", default=None, help="Target function or 'all'")
    p.add_argument("--llm", action="store_true", help="Analyze with LLM")
    p.add_argument("--validate", action="store_true", help="Run validation")
    p.add_argument("--apply", action="store_true", help="Apply suggestions")

    # self-perfect
    p = subparsers.add_parser("self-perfect", help="Self-perfect: self-healing code")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument(
        "--apply",
        action="store_true",
        help="Allow in-place file rewrites (without it the command only warns)",
    )

    # self-consistency
    p = subparsers.add_parser("self-consistency", help="Self-consistency: LLM consistency check")
    p.add_argument("target", help="Target (function or file:path.py)")
    p.add_argument("--temperature", type=float, default=0.7)
    p.add_argument("--votes", type=int, default=3, help="Number of votes (n_votes)")
    p.add_argument("--json", action="store_true")

    # architect
    p = subparsers.add_parser("architect", help="Architecture suggestions")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--json", action="store_true")

    # advisor
    p = subparsers.add_parser("advisor", help="Development suggestions")
    p.add_argument("--file", "-f", default=None)

    # benchmark
    p = subparsers.add_parser("benchmark", help="Performance benchmark")
    p.add_argument("--trend", action="store_true", help="Show trend analysis")
    p.add_argument("--path", default=None, help="Project path")
    p.add_argument("--json", action="store_true")
    p.add_argument("--iterations", type=int, default=10)


# ---------------------------------------------------------------------------
# Komut functions
# ---------------------------------------------------------------------------


def cmd_xref(args: argparse.Namespace) -> int:
    """Cross-reference: karsili referans."""
    fmt = OutputFormatter()
    try:

        xr = CrossReference()
        if not xr.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        callers = xr.who_calls(args.target)
        callees = xr.who_imports(args.target)
        fmt.console.print(f"\n[bold]🔗 XRef: {args.target}[/bold]")
        fmt.console.print(f"  Callers: {len(callers)}")
        for c in callers[:15]:
            fmt.console.print(f"    → {c}")
        fmt.console.print(f"  Callees: {len(callees)}")
        for c in callees[:15]:
            fmt.console.print(f"    → {c}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_depgraph(args: argparse.Namespace) -> int:
    """Dependency graph."""
    fmt = OutputFormatter()
    try:

        dg = DepGraph()
        if not dg.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.file:
            deps = dg.import_tree(args.file, max_depth=args.max_depth)
        elif args.function:
            deps = dg.call_chain(args.function, max_depth=args.max_depth)
        else:
            deps = dg.stats

        if args.json:

            print(_json.dumps(deps, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]🔀 Dependency graph[/bold]")
            for d in deps.get("edges", [])[:30]:
                fmt.console.print(f"  {d.get('source', '?')} → {d.get('target', '?')}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_legal(args: argparse.Namespace) -> int:
    """Lisans/uyumluluk analysis."""
    fmt = OutputFormatter()
    try:

        la = LegalAnalyzer()
        if not la.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = la.analyze(args.file) if args.file else la.analyze_all()  # type: ignore[attr-defined]

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]⚖️  Lisans Analysis[/bold]")
            for r in (result.get("files", result) if isinstance(result, dict) else result):
                fmt.console.print(f"  {r.get('file', '?')}: {r.get('license', '?')}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_testgen(args: argparse.Namespace) -> int:
    """Test olusturucu."""
    fmt = OutputFormatter()
    try:

        tg = TestGenerator()
        if not tg.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.function:
            tests = tg.generate_for_function(args.function)  # type: ignore[attr-defined]
        elif args.file:
            tests = tg.generate_for_file(args.file)  # type: ignore[attr-defined]
        else:
            fmt.print_error("--function or --file must be given.")
            return 1

        fmt.console.print("\n[bold]🧪 Created Testler:[/bold]\n")
        for t in tests[:5]:
            fmt.console.print(f"  {t.get('name', t.get('content', ''))[:200]}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_refactor(args: argparse.Namespace) -> int:
    """Refactoring suggestions."""
    fmt = OutputFormatter()
    try:

        re = RefactorEngine()
        if not re.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.function:
            suggestions = re.analyze_function(args.function)  # type: ignore[attr-defined]
        elif args.file:
            suggestions = re.analyze_file(args.file)
        else:
            fmt.print_error("--function or --file must be given.")
            return 1

        if args.json:

            print(_json.dumps(suggestions, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🔧 Refactoring Suggestions ({len(suggestions)}):[/bold]")
            for s in suggestions[:20]:
                fmt.console.print(
                    f"  🟡 {s.get('file', '?')}:{s.get('line', '?')} — "
                    f"{s.get('message', s.get('suggestion', ''))[:80]}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_self_perfect(args: argparse.Namespace) -> int:
    """Self-perfect: kod kendini iyilestirir."""
    fmt = OutputFormatter()
    try:

        sp = CodeReviewer()
        if not sp.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.file:
            result = sp.review_file(args.file)
        elif args.function:
            result = sp.review_function(args.function)
        else:
            result = sp.review_all()

        fmt.console.print("\n[bold]✨ Self-Perfect Sonucu:[/bold]\n")
        fmt.console.print(f"  {_json.dumps(result, indent=2, ensure_ascii=False)[:1000]}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_self_consistency(args: argparse.Namespace) -> int:
    """Self-consistency: LLM tutarlilik kontrolu."""
    fmt = OutputFormatter()
    try:

        sc = SelfConsistentRefactor(LLMClient())
        result = sc.suggest_with_consistency(args.target, target_name=args.target, n_votes=args.votes)

        fmt.console.print(f"\n[bold]🔄 Self-Consistency: {args.target}[/bold]")
        fmt.console.print(f"  Consensus: {result.get('consensus', '?')}")
        fmt.console.print(f"  Confidence: {result.get('confidence', '?')}")
        for r in result.get("votes", result.get("responses", []))[:5]:
            fmt.console.print(f"    → {r.get('suggestion', r.get('answer', str(r)))[:120]}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_architect(args: argparse.Namespace) -> int:
    """Mimari suggestions."""
    fmt = OutputFormatter()
    try:

        arch = ArchitectureAnalyzer()
        if not arch.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result: Any
        if args.file:
            result = arch.layer_summary()
        elif args.function:
            result = arch.detect_architecture()
        else:
            result = arch.layer_summary()

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]🏗️ Mimari Analysis[/bold]")
            if isinstance(result, dict):
                fmt.console.print(f"  {_json.dumps(result, indent=2, ensure_ascii=False)[:1000]}")
            else:
                fmt.console.print(f"  {result}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_advisor(args: argparse.Namespace) -> int:
    """Gelistirme suggestions."""
    fmt = OutputFormatter()
    try:

        adv = ProactiveAdvisor()
        if not adv.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = adv.briefing()

        fmt.console.print("\n[bold]💡 Gelistirme Suggestions[/bold]")
        fmt.console.print(f"  {result}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_benchmark(args: argparse.Namespace) -> int:
    """Performans benchmark."""
    fmt = OutputFormatter()
    try:

        br = BenchmarkRunner()
        result = br.run()

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]⏱️ Benchmark Sonuclari[/bold]")
            for name, r in result.items():
                fmt.console.print(
                    f"  {name}: {r.get('mean', '?')}ms (min: {r.get('min', '?')}, " f"max: {r.get('max', '?')})"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1
