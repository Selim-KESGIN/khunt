"""pdfreport — Professional PDF report command."""

import argparse
from pathlib import Path

from output_formatter import OutputFormatter


def cmd_pdfreport(args: "argparse.Namespace") -> int:
    """Professional PDF raporu olusturur."""
    fmt = OutputFormatter()
    try:
        from pdf_report import PDFReportGenerator

        fmt.print_info("📄 Veriler toplaniyor ve PDF olusturuluyor...")

        gen = PDFReportGenerator()
        gen.collect()
        path = gen.save(args.output)

        size_kb = Path(path).stat().st_size / 1024
        fmt.print_success(f"PDF raporu olusturuldu: {path} ({size_kb:.0f} KB)")

        if args.open_pdf:
            import subprocess as _sp

            _sp.run(["xdg-open", path], stderr=_sp.DEVNULL, stdout=_sp.DEVNULL)

        return 0
    except ImportError as e:  # noqa: F841
        fmt.print_error("reportlab yuklu degil: pip install reportlab")
        return 1
    except Exception as e:
        fmt.print_error(f"PDF olusturulamadi: {e}")
        return 1
