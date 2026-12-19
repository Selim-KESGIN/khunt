"""owasp — OWASP Top 10 security scan command."""

import argparse

from output_formatter import OutputFormatter


def cmd_owasp(args: "argparse.Namespace") -> int:
    """OWASP Top 10 guvenlik taramasi yapar."""
    fmt = OutputFormatter()
    try:
        from bug_scanner import BugScanner
        from owasp_scanner import OWASPScanner

        bs = BugScanner()
        if not bs.load():
            fmt.print_error("Metadata bulunamadi.")
            return 1

        bugs = bs.scan_function(args.target) if args.target else bs.scan()
        if not bugs:
            fmt.print_warning("Bug bulunamadi.")
            return 0

        scanner = OWASPScanner()
        classified = scanner.scan(bugs)

        if args.json:
            import json as _json

            print(_json.dumps(classified, indent=2, ensure_ascii=False))
        else:
            from collections import Counter

            cats = Counter(c.get("owasp_category", "?") for c in classified)
            fmt.console.print(
                f"\n[bold]🛡️ OWASP Top 10 Analizi: {len(classified)} bug[/bold]"
            )
            fmt.console.print("\n[bold]Kategorilere gore:[/bold]")
            for cat, count in cats.most_common():
                fmt.console.print(f"  {cat}: {count}")
            if classified:
                fmt.console.print("\n[bold]En kritik:[/bold]")
                for c in classified[:5]:
                    cvss = c.get("cvss_score", 0)
                    sev = "🔴" if cvss >= 7 else "🟡" if cvss >= 4 else "ℹ️"
                    fmt.console.print(
                        f"  {sev} [{c.get('owasp_category', '?')}] {c.get('message', '')[:80]} (CVSS: {cvss})"
                    )
        return 0
    except ImportError as e:
        fmt.print_error(f"Modul yuklenemedi: {e}")
        return 1
