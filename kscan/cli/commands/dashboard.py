"""dashboard — Health dashboard command."""

import argparse

from dashboard import HealthDashboard
from output_formatter import OutputFormatter


def cmd_dashboard(args: "argparse.Namespace") -> int:
    """Proje saglik dashboardunu gosterir."""

    fmt = OutputFormatter()

    dash = HealthDashboard()
    if not dash.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1
    if args.json:
        path = dash.export_json()
        fmt.print_success(f"JSON export: {path}")
        return 0
    dash.show()
    return 0
