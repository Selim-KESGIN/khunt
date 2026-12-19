"""brief — Daily briefing command."""

import argparse
import json as _json

from advisor import ProactiveAdvisor
from output_formatter import OutputFormatter


def cmd_brief(args: "argparse.Namespace") -> int:
    """Gunluk brifing."""

    fmt = OutputFormatter()

    advisor = ProactiveAdvisor()
    if not advisor.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    if args.json:

        print(_json.dumps(advisor.quick_scan(), indent=2))  # type: ignore[attr-defined]
        return 0
    fmt.console.print(advisor.briefing())
    return 0
