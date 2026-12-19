"""docs — Documentation generation command."""

import argparse

from autodoc import DocGenerator
from output_formatter import OutputFormatter


def cmd_docs(args: "argparse.Namespace") -> int:
    """Otomatik dokumantasyon."""

    fmt = OutputFormatter()

    dg = DocGenerator()
    if not dg.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    if args.action == "generate":
        saved = dg.save_all(args.output)
        fmt.print_success(f"Dokumantasyon: {args.output}/ ({len(saved)} file)")
        for fname, size in sorted(saved.items()):
            fmt.print_info(f"  {fname} ({size} chars)")
    elif args.action == "function" and args.target:
        md = dg.function_doc(args.target)
        fmt.console.print(md)
    elif args.action == "file" and args.target:
        md = dg.file_doc(args.target)
        fmt.console.print(md)
    else:
        fmt.print_warning("Kullanim: docs generate|function|file <target>")
    return 0
