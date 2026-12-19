"""Code-RAG Pro - Analysis komutlari.

Kapsam: report, review, smart-risk, patterns, insights, autodoc,
standards, analyze, chain, enrich, trend, validate, full-scan,
pdf-report, quick-scan, pro-report.
"""

import argparse
import json as _json
import subprocess as _sp
from pathlib import Path
from typing import Any

from analyzer_context import AnalyzerContext
from autodoc import DocGenerator
from exceptions import validate_path
from insights import Insights
from output_formatter import OutputFormatter
from patterns import PatternDetector
from pdf_report import PDFReportGenerator
from professional_report import ProfessionalReport
from rag_engine import RAGEngine
from report import ReportGenerator
from reviewer import CodeReviewer
from rule_chain import RuleChainEngine
from smart_risk import SmartRiskModel
from standards_checker import StandardsChecker
from validator import RefactoringValidator

# ---------------------------------------------------------------------------
# Yardimcilar
# ---------------------------------------------------------------------------


def _parse_skip(raw: str | None) -> list[str] | None:
    """'--skip bug_scanner,git_intel' -> ['bug_scanner', 'git_intel']."""
    if not raw:
        return None
    return [x.strip() for x in raw.split(",") if x.strip()]


# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # report
    p = subparsers.add_parser("report", help="Detailed analysis report")
    p.add_argument(
        "--section",
        choices=["quality", "security", "complexity", "test", "all"],
        default="all",
    )
    p.add_argument("--output", "-o", default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("--format", "-f", choices=["md", "html", "json"], default="md")

    # review
    p = subparsers.add_parser("review", help="Code review")
    p.add_argument("target", nargs="?", default="all", help="File, function or 'all'")
    p.add_argument("--type", choices=["all", "file", "function"], default="all")
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--json", action="store_true")

    # smart-risk
    p = subparsers.add_parser("smart-risk", help="Smart risk scoring")
    p.add_argument("target", help="Function name")

    # patterns
    p = subparsers.add_parser("patterns", help="Code pattern detection")
    p.add_argument("--pattern", default=None, help="Specific pattern")
    p.add_argument("--json", action="store_true")

    # insights
    ip = subparsers.add_parser("insights", help="Code visibility")
    isp = ip.add_subparsers(dest="insight_command")
    hs = isp.add_parser("hotspots")
    hs.add_argument("--top_n", type=int, default=10)
    fh = isp.add_parser("files")
    fh.add_argument("--top_n", type=int, default=10)
    isp.add_parser("summary")
    isp.add_parser("risks")

    # autodoc
    p = subparsers.add_parser("autodoc", help="Automatic documentation")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--output", "-o", default=None)

    # standards
    p = subparsers.add_parser("standards", help="Code standards check")
    p.add_argument("--rules", default=None, help="Rule filter (comma-separated)")
    p.add_argument("--detail", action="store_true")
    p.add_argument("--no-deviation", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--limit", type=int, default=0)

    # analyze
    p = subparsers.add_parser("analyze", help="Cross-analyzer analysis")
    p.add_argument("target", default="all")
    p.add_argument("--top-n", type=int, default=10)

    # chain
    p = subparsers.add_parser("chain", help="Rule chain")
    p.add_argument("target", help="Function")
    p.add_argument("--rules-file", default=None)

    # enrich
    p = subparsers.add_parser("enrich", help="Rich context analysis")
    p.add_argument("function", help="Function")
    p.add_argument("--json", action="store_true")

    # trend
    p = subparsers.add_parser("trend", help="Complexity trend")
    p.add_argument("function", help="Function")
    p.add_argument("--json", action="store_true")

    # validate
    p = subparsers.add_parser("validate", help="Refactoring suggestion validation")
    p.add_argument("--original", required=True)
    p.add_argument("--suggested", required=True)
    p.add_argument("--json", action="store_true")

    # full-scan
    p = subparsers.add_parser("full-scan", help="Real full scan (26 analyzers)")
    p.add_argument("path", nargs="?", default=".", help="Project directory")
    p.add_argument("--output", "-o", default=None)
    p.add_argument("--top-n", type=int, default=10)
    p.add_argument("--skip", default=None)
    p.add_argument(
        "--fast",
        action="store_true",
        help="Only the 5 cross-risk analyzers (legacy full-scan)",
    )
    p.add_argument(
        "--no-cache",
        action="store_true",
        help="Skip the result cache (force a fresh scan)",
    )
    p.add_argument(
        "--sarif",
        nargs="?",
        const="",
        default=None,
        metavar="YOL",
        help="Write a SARIF 2.1.0 report (defaults to .sarif next to the report)",
    )
    p.add_argument(
        "--baseline",
        nargs="?",
        const="",
        default=None,
        metavar="YOL",
        help="Compare against a reference scan (highlights new findings); defaults to data/baseline.json",
    )
    p.add_argument(
        "--save-baseline",
        nargs="?",
        const="",
        default=None,
        metavar="YOL",
        help="Save this scan as a reference (default: data/baseline.json)",
    )
    p.add_argument(
        "--strictness",
        type=int,
        default=1,
        choices=range(1, 10),
        help="Confidence threshold 1-9 (default 1=all); only findings >=N go to SARIF",
    )
    p.add_argument(
        "--base",
        default=None,
        metavar="REF",
        help="Diff / merge-review mode: scan only .py files changed between <REF> and the working tree (git repo; e.g. --base HEAD~1, --base main)",
    )

    # pdf-report
    p = subparsers.add_parser("pdf-report", help="Generate PDF report")
    p.add_argument("--output", "-o", default="./report.pdf")
    p.add_argument("--open", action="store_true", dest="open_pdf")

    # quick-scan
    p = subparsers.add_parser("quick-scan", help="Quick scan + report")
    p.add_argument("path", help="Project directory")
    p.add_argument("--skip", default=None, help="Analyzers to skip (comma-separated)")
    p.add_argument("--md-output", "-o", default=None, help="Markdown report output file")

    # pro-report
    p = subparsers.add_parser("pro-report", help="Professional multi-format report")
    p.add_argument("--type", choices=["executive", "security", "compliance"], default="executive")
    p.add_argument("--format", choices=["html", "markdown"], default="html")
    p.add_argument("--output", "-o", default=None)

    # backup
    p = subparsers.add_parser("backup", help="Project backup")
    p.add_argument("--output-dir", default="./backups", help="Backup directory")
    p.add_argument("--source-dir", default=".", help="Source directory")

    # docs
    p = subparsers.add_parser("docs", help="Generate documentation")
    p.add_argument(
        "action",
        choices=["generate", "function", "file"],
        default="generate",
        nargs="?",
        help="Action",
    )
    p.add_argument("target", nargs="?", default=None, help="Target (function or file)")
    p.add_argument("--output", "-o", default="./docs", help="Output directory")

    # domain
    dp = subparsers.add_parser("domain", help="Domain plugin management")
    dsp = dp.add_subparsers(dest="action")
    dl = dsp.add_parser("list", help="List plugins")
    dl.add_argument("--json", action="store_true")
    e = dsp.add_parser("enable", help="Enable plugin")
    e.add_argument("--plugin", required=True)
    d = dsp.add_parser("disable", help="Disable plugin")
    d.add_argument("--plugin", required=True)
    a = dsp.add_parser("analyze", help="Analyze with plugin")
    a.add_argument("--plugin", required=True)
    a.add_argument("--json", action="store_true")
    s = dsp.add_parser("scan", help="Scan with plugin")
    s.add_argument("--plugin", required=True)
    s.add_argument("--json", action="store_true")

    # projects
    pp = subparsers.add_parser("projects", help="Multi-project management")
    psp = pp.add_subparsers(dest="action")
    psp.add_parser("list", help="List projects")
    psp.add_parser("current", help="Active project")
    a = psp.add_parser("add", help="Add project")
    a.add_argument("--name", "-n", required=True)
    a.add_argument("--path", "-p", required=True)
    r = psp.add_parser("remove", help="Delete project")
    r.add_argument("--name", "-n", required=True)
    sw = psp.add_parser("switch", help="Switch profile")
    sw.add_argument("--name", "-n", required=True)

    # prompts
    p = subparsers.add_parser("prompts", help="LLM prompt templates")
    p.add_argument("--list", action="store_true", help="List templates")
    p.add_argument("--show", default=None, help="Show template")


# ---------------------------------------------------------------------------
# Komut functions
# ---------------------------------------------------------------------------


def cmd_report(args: argparse.Namespace) -> int:
    """Detayli analysis report."""
    fmt = OutputFormatter()
    try:

        rg = ReportGenerator()
        stats = rg.collect()
        if not stats:
            fmt.print_error("Metadata bulunamadi.")
            return 1
        report = rg.render_markdown()
        if args.json:

            print(_json.dumps(report, indent=2, ensure_ascii=False))
        elif args.output:
            Path(args.output).write_text(report, encoding="utf-8")
            fmt.print_success(f"Report kaydedildi: {args.output}")
        else:
            fmt.console.print(report)
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_review(args: argparse.Namespace) -> int:
    """Kod inceleme."""
    fmt = OutputFormatter()
    try:

        rev = CodeReviewer()
        if not rev.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.file:
            result = rev.review_file(args.file)
        elif args.function:
            result = rev.review_function(args.function)
        else:
            result = rev.review_all()

        if args.json:
            print(_json.dumps(result, indent=2, ensure_ascii=False))
            return 0
        else:
            if "error" in result:
                fmt.print_error(result["error"])
                return 1
            fmt.console.print("\n[bold]📋 Review Report[/bold]")
            if "total_functions" in result:
                fmt.console.print(
                    f"  Functions: {result['total_functions']} | "
                    f"Issues: {result['total_issues']} | "
                    f"Avg Score: {result.get('avg_func_score', '?')}/100"
                )
            if "worst_functions" in result:
                fmt.console.print("\n  Worst:")
                for f in result["worst_functions"][: args.top]:
                    fmt.console.print(f"    🔴 {f['name']}(): {f['score']}/100")
            return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_smartrisk(args: argparse.Namespace) -> int:
    """Akilli risk skorlamasi."""
    fmt = OutputFormatter()
    try:

        ctx = AnalyzerContext()
        if not ctx.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1
        engine = RuleChainEngine()
        model = SmartRiskModel()
        model.load_history()
        result = ctx.analyze(args.target)
        if "error" in result:
            fmt.print_error(result["error"])
            return 1
        findings = engine.evaluate(result)
        score = model.evaluate(result, findings)
        icon = {"critical": "🔴", "high": "🟡", "medium": "🟠", "low": "🟢"}.get(score["risk_level"], "•")
        fmt.console.print(f"\n[bold]🎯 Smart Risk: {score['function']}()[/bold]")
        fmt.console.print(
            f"  {icon} Final: {score['final_score']} ({score['risk_level']}) | "
            f"Base: {score['base_risk']} | Rules: {score['rule_penalty']}"
        )
        if score.get("bayes_adjustment"):
            fmt.console.print(f"  Bayes: {score['bayes_adjustment']}")
        fmt.console.print(f"  [dim]{score['summary']}[/dim]")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_patterns(args: argparse.Namespace) -> int:
    """Kod desen tespiti."""
    fmt = OutputFormatter()
    try:

        pd = PatternDetector()
        if not pd.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        results = pd.detect()
        if args.pattern:
            results = [r for r in results if r.get("pattern") == args.pattern]

        if args.json:

            print(_json.dumps(results, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🔍 Pattern Tespiti ({len(results)}):[/bold]")
            for r in results[:20]:
                fmt.console.print(
                    f"  🟡 {r.get('pattern', '?')}: {r.get('file', '?')}:{r.get('line', '?')} "
                    f"({r.get('confidence', '?')})"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_insights(args: argparse.Namespace) -> int:
    """Kod gorunurluk."""
    fmt = OutputFormatter()
    try:

        ins = Insights()
        if not ins.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        results: list[dict[str, Any]]
        if args.file:
            results = ins.file_hotspots(top_n=args.top)
        elif args.function:
            results = ins.hotspots(top_n=args.top)
        else:
            results = [ins.summary()]

        if args.json:

            print(_json.dumps(results, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]💡 Insights ({len(results)}):[/bold]")
            for r in results[: args.top]:
                fmt.console.print(
                    f"  💡 {r.get('function', r.get('file', '?'))}: {r.get('insight', r.get('message', ''))[:100]}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_docs(args: argparse.Namespace) -> int:
    """Otomatik dokumantasyon."""
    fmt = OutputFormatter()
    try:

        dg = DocGenerator()
        if not dg.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.file:
            docs = dg.file_doc(args.file)
        else:
            docs = dg.project_docs()

        if args.output:
            Path(args.output).write_text(docs, encoding="utf-8")
            fmt.print_success(f"Dokumantasyon kaydedildi: {args.output}")
        else:
            fmt.console.print(docs)
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_standards(args: argparse.Namespace) -> int:
    """Kod standartlari kontrolu."""
    fmt = OutputFormatter()
    try:

        checker = StandardsChecker()
        violations = checker.check_all()

        if args.rules:
            rule_ids = {r.strip() for r in args.rules.split(",")}
            violations = [v for v in violations if v.rule_id in rule_ids]

        if not args.no_deviation:
            violations = [v for v in violations if not v.deviation]

        summary = checker.summary()

        if args.json:

            result = {
                "summary": {k: v for k, v in summary.items() if k != "top_violations"},
                "violations": [
                    {
                        "rule_id": v.rule_id,
                        "file": v.file,
                        "line": v.line,
                        "message": v.message,
                    }
                    for v in violations
                ],
            }
            print(_json.dumps(result, indent=2, ensure_ascii=False))
            return 0

        fmt.console.print(f"\n[bold]📐 Standards: {summary['score']}/100 ({summary['grade']})[/bold]")
        fmt.console.print(f"  Violations: {summary['total_violations']}")
        for v in violations[: (args.limit or 20)]:
            icon = {"FAIL": "🔴", "WARN": "🟡", "INFO": "i️"}.get(v.severity, "•")
            fmt.console.print(f"  {icon} [{v.rule_id}] {v.message[:80]}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_analyze(args: argparse.Namespace) -> int:
    """Cross-analyzer analysis."""
    fmt = OutputFormatter()
    try:

        ctx = AnalyzerContext()
        if not ctx.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.target == "all":
            results = ctx.analyze_all(top_n=args.top_n)
            fmt.console.print(f"\n[bold]🔍 Cross-Analyzer Top {len(results)}[/bold]")
            for i, r in enumerate(results, 1):
                icon = {
                    "critical": "🔴",
                    "high": "🟡",
                    "medium": "🟠",
                    "low": "🟢",
                }.get(r["risk_level"], "•")
                fmt.console.print(
                    f"  [{i:2d}] {icon} [cyan]{r['function']}[/cyan] "
                    f"(risk:{r['combined_risk']}) @ {r['file']}:{r['line']}"
                )
        else:
            result = ctx.analyze(args.target)
            if "error" in result:
                fmt.print_error(result["error"])
                return 1
            fmt.console.print(f"\n[bold]🔍 {result['function']}()[/bold]")
            fmt.console.print(f"  Risk: {result['combined_risk']} ({result['risk_level']})")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_chain(args: argparse.Namespace) -> int:
    """Rule chain."""
    fmt = OutputFormatter()
    try:

        ctx = AnalyzerContext()
        if not ctx.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1
        engine = RuleChainEngine()
        if args.rules_file:
            engine.load_rules(args.rules_file)
        result = ctx.analyze(args.target)
        if "error" in result:
            fmt.print_error(result["error"])
            return 1
        findings = engine.evaluate(result)
        fmt.console.print(f"\n[bold]🔗 Rule Chain: {result['function']}()[/bold]")
        if findings:
            for f_item in findings:
                fmt.console.print(f"  🔴 [{f_item['rule_id']}] {f_item['message']}")
        else:
            fmt.console.print("  [green]No rules triggered[/green]")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_enrich(args: argparse.Namespace) -> int:
    """Zengin baglam analysis."""
    fmt = OutputFormatter()
    try:

        ctx = AnalyzerContext()
        if not ctx.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1
        result = ctx.analyze(args.function)
        if "error" in result:
            fmt.print_error(result["error"])
            return 1
        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🔬 Enrich: {result['function']}()[/bold]")
            for name, data in result.get("analyzers", {}).items():
                fmt.console.print(f"  {name}: {data.get('score', '?')}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_trend(args: argparse.Namespace) -> int:
    """Karmasiklik trendi."""
    fmt = OutputFormatter()
    try:

        ctx = AnalyzerContext()
        if not ctx.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1
        trend = ctx.trend(args.function)  # type: ignore[attr-defined]
        if args.json:

            print(_json.dumps(trend, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]📈 Trend: {args.function}()[/bold]")
            for entry in trend.get("history", [])[:10]:
                fmt.console.print(f"  {entry.get('timestamp', '?')}: {entry.get('score', '?')}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_validate(args: argparse.Namespace) -> int:
    """Refactoring suggestion dogrulama."""
    fmt = OutputFormatter()
    try:

        rv = RefactoringValidator()
        orig_path = validate_path(args.original)
        sugg_path = validate_path(args.suggested)
        original = orig_path.read_text(encoding="utf-8") if orig_path.exists() else args.original
        suggested = sugg_path.read_text(encoding="utf-8") if sugg_path.exists() else args.suggested
        result = rv.validate(original, suggested)
        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print("\n[bold]✅ Validate[/bold]")
            fmt.console.print(f"  Valid: {result.get('valid', '?')}")
            for issue in result.get("issues", []):
                fmt.console.print(f"  🔴 {issue}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_fullscan(args: argparse.Namespace) -> int:
    """Real full scan (26 analyzers).

    When `--fast` is given, only the 5 legacy cross-risk analyzers run.
    quick-scan da bu function cagirir; o namespace'te top_n/output/skip
    may not be defined in that namespace -> fallback defaults via getattr.
    """
    import os

    fmt = OutputFormatter()
    from pathlib import Path

    if getattr(args, "path", None) and not Path(args.path).exists():
        fmt.print_error(f"Dizin bulunamadi: {args.path}")
        return 2
    skip = _parse_skip(getattr(args, "skip", None))
    top_n = int(getattr(args, "top_n", 10))
    output = getattr(args, "output", None)
    fast = bool(getattr(args, "fast", False))

    try:
        if fast:
            return _fullscan_fast(args.path, top_n, skip, output, fmt)

        from full_scan import FullScanSuite

        llm_acik = os.environ.get("KSCAN_LLM") == "1"
        use_cache = not bool(getattr(args, "no_cache", False))

        # E4: diff/merge-review modu — yalniz degisen .py dosyalarini tara
        base_ref = getattr(args, "base", None)
        diff_dosyalar: list[str] = []
        meta_kullanim: str | None = None
        if base_ref:
            diff_sonu = _diff_py_files(args.path, base_ref)
            if diff_sonu is None:
                fmt.print_error(f"diff mode: project is not a git repository: {args.path}")
                return 1
            diff_dosyalar = diff_sonu
            if not diff_dosyalar:
                fmt.print_info("Diff modu: degisen .py file none — tam (normal) scan yapilacak")
            else:
                meta_ana = Path("./data/code_metadata.json")
                if not meta_ana.exists():
                    fmt.print_error("Diff modu: metadata none — once `kscan index <proje>` run")
                    return 1
                meta_listesi = _json.loads(meta_ana.read_text(encoding="utf-8"))
                kume = set(diff_dosyalar)
                filtreli = [c for c in meta_listesi if isinstance(c, dict) and c.get("file") in kume]
                if filtreli:
                    diff_meta = "./data/diff_metadata.json"
                    Path(diff_meta).write_text(_json.dumps(filtreli, ensure_ascii=False), encoding="utf-8")
                    meta_kullanim = diff_meta
                    fmt.print_info(
                        f"Diff modu: {len(diff_dosyalar)} degisen .py file "
                        f"({len(filtreli)} chunk) — yalniz bunlar scan kapsaminda"
                    )
                else:
                    fmt.print_info("diff mode: changed files have no metadata pieces — running a full scan")
                    diff_dosyalar = []

        suite = FullScanSuite(
            args.path,
            top_n=top_n,
            skip=skip,
            llm=llm_acik,
            use_cache=use_cache,
            meta_path=meta_kullanim,
        )
        report = suite.run()
        if "error" in report:
            fmt.print_error(report["error"])
            return 1

        if diff_dosyalar:
            report["diff"] = {
                "base": base_ref,
                "dosya_sayisi": len(diff_dosyalar),
                "files": [os.path.relpath(d, args.path) for d in diff_dosyalar],
            }

        # Report dosyasi: --output verilmediyse data/ altina yaz
        if output is None:
            from datetime import datetime as _dt

            output = f"./data/full_scan_{_dt.now().strftime('%Y%m%d_%H%M%S')}.json"
        Path(output).write_text(_json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

        # SARIF in memory (also needed for baseline comparison)
        sarif = None
        try:
            from sarif_export import build_sarif
            from strictness import filter_by_strictness

            sarif = build_sarif(report)
            esik = int(getattr(args, "strictness", 1) or 1)
            if esik > 1:
                once = len(sarif["runs"][0]["results"])
                sarif["runs"][0]["results"] = filter_by_strictness(sarif["runs"][0]["results"], esik)
                report["strictness"] = {
                    "esik": esik,
                    "shown": len(sarif["runs"][0]["results"]),
                    "filtrelendi": once - len(sarif["runs"][0]["results"]),
                }
            if diff_dosyalar:
                # Diff modu: SARIF'e yalniz degisen dosyalardaki findings girer
                # (proje seviyesi / dosyasiz findings diff denetimine girmez).
                kume = set(diff_dosyalar)
                tutulacak = []
                for r in sarif["runs"][0]["results"]:
                    art = r["locations"][0]["physicalLocation"]["artifactLocation"]
                    uri = str(art.get("uri", ""))
                    absolute = (
                        os.path.normpath(os.path.join(args.path, uri))
                        if art.get("uriBaseId") == "ROOT"
                        else os.path.normpath(uri)
                    )
                    if absolute in kume:
                        tutulacak.append(r)
                once = len(sarif["runs"][0]["results"])
                sarif["runs"][0]["results"] = tutulacak
                report["diff"]["sarif_filtre"] = {
                    "toplam": once,
                    "degisen_dosyada": len(tutulacak),
                }
        except ImportError as e:
            fmt.print_error(f"SARIF disari module could not be loaded: {e}")

        sarif_yolu = getattr(args, "sarif", None)
        if sarif_yolu is not None and sarif is not None:
            _write_sarif_dict(sarif, sarif_yolu or str(Path(output).with_suffix(".sarif")), fmt)

        # Baseline save (bu scan = new referans)
        if getattr(args, "save_baseline", None) is not None and sarif is not None:
            bl_yolu = getattr(args, "save_baseline") or "./data/baseline.json"
            Path(bl_yolu).parent.mkdir(parents=True, exist_ok=True)
            Path(bl_yolu).write_text(_json.dumps(sarif, indent=2, ensure_ascii=False), encoding="utf-8")
            fmt.print_success(f"Baseline kaydedildi: {bl_yolu}")

        # Baseline karsilastirma (new problems)
        bl_begen = getattr(args, "baseline", None)
        if bl_begen is not None and sarif is not None:
            bl_yol = bl_begen or "./data/baseline.json"
            if not Path(bl_yol).exists():
                fmt.print_error(f"Baseline dosyasi none: {bl_yol} (once --save-baseline run)")
                return 1
            try:
                from baseline_diff import diff_baselines

                old = _json.loads(Path(bl_yol).read_text(encoding="utf-8"))
                report["baseline"] = diff_baselines(old["runs"][0]["results"], sarif["runs"][0]["results"])
                # write back to the report file (with the baseline section)
                Path(output).write_text(_json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
                fmt.console.print(f"\n[bold]📌 {report['baseline']['summary']}[/bold]")
            except (KeyError, _json.JSONDecodeError) as e:
                fmt.print_error(f"Baseline okunamadi: {e}")
                return 1

        if diff_dosyalar:
            # Diff bolumu (sarif_filtre dahil) report dosyasina back yazilir
            Path(output).write_text(_json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

        _print_fullscan_summary(report, fmt)
        fmt.print_success(f"Full scan report: {output}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def _diff_py_files(project: str, base_ref: str) -> list[str]:
    """<base_ref>..calisma-tree between degisen .py dosyalarinin absolute yolu.

    Returns an error (None) when not a git repo; an empty list when there are no changes.
    Untracked (new) files da kapsama alinir (pre-commit in terms of dogru).
    """
    import subprocess

    def _git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", project, *args], capture_output=True, text=True, timeout=30)

    kontrol = _git("rev-parse", "--git-dir")
    if kontrol.returncode != 0:
        return None  # type: ignore[return-value]

    degisen: set[str] = set()
    d = _git("diff", "--name-only", base_ref, "--", "*.py")
    if d.returncode == 0:
        degisen.update(x.strip() for x in d.stdout.splitlines() if x.strip())
    u = _git("ls-files", "--others", "--exclude-standard", "--", "*.py")
    if u.returncode == 0:
        degisen.update(x.strip() for x in u.stdout.splitlines() if x.strip())

    import os

    return [os.path.join(project, x) for x in sorted(degisen)]


def _write_sarif_dict(sarif: dict, path: str, fmt: OutputFormatter) -> None:
    """Ready SARIF 2.1.0 dokumanini dosyaya author (standart CI/IDE formati)."""
    try:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(_json.dumps(sarif, indent=2, ensure_ascii=False), encoding="utf-8")
        fmt.print_success(f"SARIF report: {path}")
    except OSError as e:
        fmt.print_error(f"SARIF yazilamadi: {e}")


def _fullscan_fast(path: str, top_n: int, skip: list | None, output: str | None, fmt: OutputFormatter) -> int:
    """Old full-scan: yalniz 5 cross-risk analizor."""
    engine = RAGEngine()
    engine.index(path, glob_pattern="*.py")
    engine.load_index()

    ctx = AnalyzerContext(skip=skip, project_path=path)
    if not ctx.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    results = ctx.analyze_all(top_n=top_n)
    if output:
        Path(output).write_text(_json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
        fmt.print_success(f"Report kaydedildi: {output}")
    else:
        fmt.console.print(f"\n[bold]🔍 Full Scan (fast, 5 analizor): {len(results)} finding[/bold]")
        for i, r in enumerate(results[:top_n], 1):
            fmt.console.print(f"  [{i}] {r['function']} @ {r['file']}:{r['line']} " f"(risk:{r['combined_risk']})")
    return 0


def _print_fullscan_summary(report: dict, fmt: OutputFormatter) -> None:
    """Full scan sonucunu konsola summary tablo olarak yazdirir."""
    env = report.get("inventory", {})
    sayac = env.get("durum_sayisi", {})
    fmt.console.print(f"\n[bold]🔍 Full scan: {report.get('proje')}[/bold]")
    idx = report.get("index", {})
    fmt.console.print(f"  Index: {idx.get('file', 0)} file / {idx.get('chunk', 0)} chunk / {idx.get('sure_sn', 0)}sn")
    fmt.console.print(
        f"  Analizor state: ✅ {sayac.get('calisti', 0)} calisti | "
        f"⚠️ {sayac.get('could not run', 0)} could not run | "
        f"⏭️ {sayac.get('skipped', 0)} skipped | ℹ️ {sayac.get('not', 0)} not"
    )
    cache = report.get("cache")
    if cache and cache != "disabled":
        ikon = {"hit": "♻️", "miss": "🆕"}.get(cache, cache)
        fmt.console.print(f"  On bellek: {ikon} {cache} (kod degismedikce sonuc aninda doner)")
    fmt.console.print(f"  Toplam sure: {report.get('suresi_sn', 0)}sn\n")

    for ad, v in env.get("liste", {}).items():
        ikon = {
            "calisti": "✅",
            "could not run": "⚠️",
            "skipped": "⏭️",
            "not": "ℹ️",
        }.get(v["state"], "?")
        not_ = (v.get("not") or "")[:90]
        fmt.console.print(f"  {ikon} {ad:<20} {not_}")

    # En riskli functions (cross-risk)
    cross = report.get("analizorler", {}).get("cross_risk_5", {})
    func = cross.get("sonuc", {}).get("fonksiyonlar", []) if isinstance(cross.get("sonuc"), dict) else []
    if func:
        fmt.console.print("\n[bold]🔴 En riskli functions (5 cross-risk analizor):[/bold]")
        for i, r in enumerate(func[:5], 1):
            fmt.console.print(
                f"  [{i}] {r['function']} @ {r['file']}:{r['line']} (risk:{r['combined_risk']}, {r['risk_level']})"
            )


def cmd_pdfreport(args: argparse.Namespace) -> int:
    """PDF report create."""
    fmt = OutputFormatter()
    try:

        gen = PDFReportGenerator()
        if not gen.load():  # type: ignore[attr-defined]
            fmt.print_error("Metadata bulunamadi.")
            return 1
        gen.generate(args.output)  # type: ignore[attr-defined]
        fmt.print_success(f"PDF report olusturuldu: {args.output}")
        if args.open_pdf:

            _sp.Popen(["open", args.output])
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1


def cmd_quickscan(args: argparse.Namespace) -> int:
    """Quick scan + report."""
    fmt = OutputFormatter()

    engine = RAGEngine()
    try:
        result = engine.index(args.path)
        if "error" in result:
            fmt.print_error(result["error"])
            return 1
        fmt.print_index_stats(result)
    finally:
        engine.close()

    # Run full scan
    try:

        ctx = AnalyzerContext(skip=_parse_skip(args.skip))
        if ctx.load():
            results = ctx.analyze_all(top_n=10)
            fmt.console.print(f"\n[bold]🔍 Quick Scan: {len(results)} finding[/bold]")
            for i, r in enumerate(results, 1):
                fmt.console.print(f"  [{i}] {r['function']} @ {r['file']}:{r['line']}")
    except ImportError:
        pass

    return 0


def cmd_proreport(args: argparse.Namespace) -> int:
    """Profesyonel multi-format report."""
    fmt = OutputFormatter()
    try:

        gen = ProfessionalReport()
        report = gen.render(args.type, args.format)
        if args.output:
            Path(args.output).write_text(report, encoding="utf-8")
            fmt.print_success(f"Report kaydedildi: {args.output}")
        else:
            fmt.console.print(report)
        return 0
    except ImportError as e:
        fmt.print_error(f"Module could not be loaded: {e}")
        return 1
