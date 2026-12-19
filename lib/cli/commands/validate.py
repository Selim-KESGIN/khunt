"""validate — Refactoring validation command."""

import argparse

from exceptions import validate_path
from output_formatter import OutputFormatter


def cmd_validate(args: "argparse.Namespace") -> int:
    """Refactoring onerisi dogrulama."""
    fmt = OutputFormatter()
    try:
        from validator import RefactoringValidator

        original_path = validate_path(args.original)
        suggested_path = validate_path(args.suggested)
        original = (
            original_path.read_text(encoding="utf-8")
            if original_path.exists()
            else args.original
        )
        suggested = (
            suggested_path.read_text(encoding="utf-8")
            if suggested_path.exists()
            else args.suggested
        )

        v = RefactoringValidator()
        result = v.validate(original, suggested)

        if args.json:
            import json as _json

            print(_json.dumps(result, indent=2, ensure_ascii=False))
        else:
            rate = result.get("pass_rate", 0)
            icon = "✅" if rate >= 75 else "⚠️" if rate >= 50 else "❌"
            fmt.console.print(f"\n[bold]{icon} Validation: {rate}%[/bold]")
            fmt.console.print(
                f"  Syntax: {'✅' if result.get('syntax_valid') else '❌'}"
            )
            fmt.console.print(
                f"  Imports: {'✅' if result.get('imports_complete') else '❌'}"
            )
            fmt.console.print(
                f"  Behavior: {'✅' if result.get('preserves_behavior') else '❌'}"
            )
            fmt.console.print(f"  Bugs: {'✅' if result.get('no_new_bugs') else '❌'}")
            if result.get("issues"):
                fmt.console.print("\n[bold]Sorunlar:[/bold]")
                for iss in result["issues"]:
                    fmt.console.print(f"  • {iss}")
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
