"""proreport — Professional multi-format report command."""

import argparse
import tempfile

from output_formatter import OutputFormatter
from professional_report import ProfessionalReport


def cmd_proreport(args: "argparse.Namespace") -> int:
    """Produce a professional multi-format report (HTML/Markdown)."""

    fmt = OutputFormatter()

    fmt.print_info(f"📊 generating report: type={args.type}, format={args.format}")

    try:
        pr = ProfessionalReport()
        content = pr.render(report_type=args.type, fmt=args.format)

        if args.output:
            saved_path = pr.save(content, args.output)
            fmt.print_success(f"✅ Report kaydedildi: {saved_path}")
        else:
            if args.format == "html":
                # temporary file to open the HTML in a browser

                tmp = tempfile.NamedTemporaryFile(suffix=f".{args.format}", delete=False, mode="w", encoding="utf-8")
                tmp.write(content)
                tmp.close()
                fmt.print_success(f"✅ report created (temporary: {tmp.name})")
                fmt.print_info("use the --output flag to save.")
            else:
                # render Markdown in the terminal
                fmt.console.print(content)

        return 0
    except Exception as e:
        fmt.print_error(f"could not create report: {e}")
        return 1
