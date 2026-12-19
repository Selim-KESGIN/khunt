"""Code-RAG Pro — Tahmin ve optimizasyon komutlari (predict, perf, feature, impact)."""

import argparse
import json as _json
from typing import Any

from feature_analyzer import FeatureAnalyzer
from impact import ImpactAnalyzer
from output_formatter import OutputFormatter
from perf_optimizer import Profiler
from predictor import RiskPredictor

# ---------------------------------------------------------------------------
# Subparser kayitlari
# ---------------------------------------------------------------------------


def register_subparsers(subparsers: Any) -> None:
    # predict
    p = subparsers.add_parser("predict", help="Bug/degisiklik tahmini")
    p.add_argument(
        "predict_command",
        choices=["all", "file", "function"],
        default="all",
        nargs="?",
        help="Tahmin tipi",
    )
    p.add_argument("target", nargs="?", default=None, help="Dosya veya fonksiyon")
    p.add_argument("--top_n", type=int, default=10, help="Top N riskli fonksiyon")

    # perf
    p = subparsers.add_parser("perf", help="Performans optimizasyon onerileri")
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--cache-stats", action="store_true", help="Cache istatistikleri")
    p.add_argument("--clear-cache", action="store_true", help="Cache temizle")
    p.add_argument("--parallel", default=None, help="Paralel analiz")
    p.add_argument("--workers", type=int, default=4, help="Worker sayisi")

    # feature
    p = subparsers.add_parser(
        "feature", help="Fonksiyon analiz (complexity, coverage, etc.)"
    )
    p.add_argument("--file", "-f", default=None)
    p.add_argument("--function", "-fn", default=None)
    p.add_argument("--compare", action="store_true", help="Feature karsilastirmasi")
    p.add_argument("--feature", default=None, help="Tek feature analizi")
    p.add_argument("--deps", action="store_true", help="Feature bagimliliklari")
    p.add_argument("--limit", type=int, default=10, help="Sonuc limiti")

    # impact
    p = subparsers.add_parser("impact", help="Etki alan analizi")
    p.add_argument("function", help="Fonksiyon adi")
    p.add_argument(
        "--compare", "-c", default=None, help="Karlastirma icin 2. fonksiyon"
    )


# ---------------------------------------------------------------------------
# Komut fonksiyonlari
# ---------------------------------------------------------------------------


def cmd_predict(args: argparse.Namespace) -> int:
    """Bug/degisiklik tahmini yapar."""
    fmt = OutputFormatter()
    try:

        pr = RiskPredictor()
        if not pr.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.file:
            preds = pr.predict_file(args.file)
        elif args.function:
            preds = pr.predict_function(args.function)
        else:
            preds = pr.top_risks(limit=args.top)

        if args.json:

            print(_json.dumps(preds, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🔮 Tahminler ({len(preds)}):[/bold]")
            for p in preds[: args.top]:
                fmt.console.print(
                    f"  🟡 {p.get('name', p.get('file', '?'))}: "
                    f"risk={p.get('risk_score', '?')}, "
                    f"reasons={p.get('reasons', [])}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_perf(args: argparse.Namespace) -> int:
    """Performans optimizasyon onerileri."""
    fmt = OutputFormatter()
    try:

        prof = Profiler()
        name = args.file or args.function or "default"
        with prof.measure(name):
            pass
        issues = prof.report()
        total = prof.total_ms()

        if args.json:

            print(
                _json.dumps(
                    {"issues": issues, "total_ms": total}, indent=2, ensure_ascii=False
                )
            )
        else:
            fmt.console.print(
                f"\n[bold]⚡ Performans Raporu ({len(issues)} entry, {total:.2f}ms):[/bold]"
            )
            for i in issues[:20]:
                fmt.console.print(
                    f"  [dim]{i.get('name', '?')}[/dim] "
                    f"— {i.get('duration_ms', '?')}ms"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_feature(args: argparse.Namespace) -> int:
    """Fonksiyon analiz: complexity, coverage, bug risk."""
    fmt = OutputFormatter()
    try:

        fa = FeatureAnalyzer()
        if not fa.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.file:
            feats = fa.detect_features(args.file)
        elif args.function:
            feats = fa.detect_features(args.function)
        else:
            feats = fa.feature_health()

        if args.json:

            print(_json.dumps(feats, indent=2, ensure_ascii=False))
        else:
            if isinstance(feats, list):
                fmt.console.print(
                    f"\n[bold]🔬 Fonksiyon Analizi ({len(feats)}):[/bold]"
                )
                for f in feats[:20]:
                    fmt.console.print(
                        f"  {f.get('name', '?')}: "
                        f"complexity={f.get('complexity', '?')} "
                        f"coverage={f.get('coverage', '?')} "
                        f"bug_risk={f.get('bug_risk', '?')}"
                    )
            else:
                fmt.console.print("\n[bold]🔬 Feature Health:[/bold]")
                fmt.console.print(
                    f"  {_json.dumps(feats, indent=2, ensure_ascii=False)}"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1


def cmd_impact(args: argparse.Namespace) -> int:
    """Etki alan analizi."""
    fmt = OutputFormatter()
    try:

        ia = ImpactAnalyzer()
        if not ia.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        result = ia.analyze(args.target)

        if args.json:

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(f"\n[bold]🌐 Etki Alan Analizi: {args.target}[/bold]")
            for fn in result.get("impacted_functions", []):
                fmt.console.print(f"  → {fn.get('name', fn.get('file', '?'))}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
