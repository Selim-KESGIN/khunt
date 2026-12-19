"""report — Comprehensive report command."""

import argparse
import json as _json

from output_formatter import OutputFormatter
from report import ReportGenerator


def cmd_report(args: "argparse.Namespace") -> int:
    """Kapsamli report."""

    fmt = OutputFormatter()

    rg = ReportGenerator()
    if args.output:
        path = rg.save(args.output, args.format)
        fmt.print_success(f"Report: {path}")
    elif args.format == "json":

        print(_json.dumps(rg.collect(), indent=2, ensure_ascii=False, default=str))
    else:
        print(rg.render_markdown())
    return 0
