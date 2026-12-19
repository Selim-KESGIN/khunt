"""clones — Code clone detection command."""

import argparse
import json as _json

from clone_detector import CloneDetector
from output_formatter import OutputFormatter


def cmd_clones(args: "argparse.Namespace") -> int:
    """Kod klonlari tespit eder (Type 1, Type 2, semantic)."""

    fmt = OutputFormatter()
    try:

        cd = CloneDetector()
        if not cd.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        if args.type == "type1":
            clones = cd.detect_type1(args.min_lines)
        elif args.type == "type2":
            clones = cd.detect_type2(args.min_lines)
        elif args.type == "semantic":
            clones = cd.find_semantic_similar(args.threshold)
        else:
            fmt.print_error(f"Bilinmeyen klon tipi: {args.type}")
            return 1

        if args.json:

            print(_json.dumps(clones, indent=2, ensure_ascii=False))
        else:
            fmt.console.print(
                f"\n[bold]🔍 Kod Klonlari ({args.type}): {len(clones)} adet[/bold]"
            )
            for c in clones[: args.limit or 15]:
                sim = c.get("similarity", c.get("score", 0))
                fmt.console.print(
                    f"  [cyan]{c.get('file_a', c.get('file1', '?'))}[/cyan]"
                    f":{c.get('line_a', c.get('line1', '?'))} "
                    f"↔ [cyan]{c.get('file_b', c.get('file2', '?'))}[/cyan]"
                    f":{c.get('line_b', c.get('line2', '?'))} "
                    f"[dim]({sim:.0%})[/dim]"
                )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
