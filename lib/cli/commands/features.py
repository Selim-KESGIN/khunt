"""features — Feature-based code analysis command."""

import argparse

from output_formatter import OutputFormatter


def cmd_features(args: "argparse.Namespace") -> int:
    """Feature-bazli kod kalitesi analizi."""
    fmt = OutputFormatter()
    try:
        from feature_analyzer import FeatureAnalyzer

        fa = FeatureAnalyzer()
        if not fa.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        features = fa.detect_features()

        if args.compare:
            comparison = fa.feature_comparison()
            fmt.console.print("\n[bold]📊 Feature Karsilastirmasi[/bold]")
            for fc in comparison[: args.limit or 10]:
                fmt.console.print(
                    f"  [cyan]{fc['feature']}[/cyan]: "
                    f"score={fc.get('score', 0):.1f} | "
                    f"bugs={fc.get('bug_count', 0)} | "
                    f"complexity={fc.get('avg_complexity', 0):.1f}"
                )
            return 0

        if args.feature:
            health = fa.feature_health(args.feature)
            if "error" in health:
                fmt.print_error(health["error"])
                return 1
            fmt.console.print(f"\n[bold]🔍 Feature: {args.feature}[/bold]")
            fmt.console.print(f"  Dosya: {health.get('file_count', 0)}")
            fmt.console.print(f"  Fonksiyon: {health.get('function_count', 0)}")
            fmt.console.print(f"  Score: {health.get('health_score', 0):.1f}/100")
            fmt.console.print(
                f"  Ort. complexity: {health.get('avg_complexity', 0):.1f}"
            )
            return 0

        if args.deps:
            deps = fa.cross_feature_deps()
            fmt.console.print("\n[bold]🔗 Feature Bagimliliklari[/bold]")
            for feat, dep_list in deps.items():
                if dep_list:
                    fmt.console.print(
                        f"  [cyan]{feat}[/cyan] → {', '.join(dep_list[:5])}"
                    )
            return 0

        # Default: list features
        fmt.console.print(f"\n[bold]🧩 Feature'lar ({len(features)}):[/bold]")
        for feat, files in sorted(features.items(), key=lambda x: -len(x[1])):
            fmt.console.print(f"  [cyan]{feat}[/cyan]: {len(files)} dosya")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
