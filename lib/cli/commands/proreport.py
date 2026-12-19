"""proreport — Professional multi-format report command."""

import argparse
import tempfile

from output_formatter import OutputFormatter
from professional_report import ProfessionalReport


def cmd_proreport(args: "argparse.Namespace") -> int:
    """Profesyonel çok formatlı rapor üret (HTML/Markdown)."""

    fmt = OutputFormatter()

    fmt.print_info(f"📊 Rapor üretiliyor: type={args.type}, format={args.format}")

    try:
        pr = ProfessionalReport()
        content = pr.render(report_type=args.type, fmt=args.format)

        if args.output:
            saved_path = pr.save(content, args.output)
            fmt.print_success(f"✅ Rapor kaydedildi: {saved_path}")
        else:
            if args.format == "html":
                # HTML'i tarayıcıda açmak için geçici dosya

                tmp = tempfile.NamedTemporaryFile(
                    suffix=f".{args.format}", delete=False, mode="w", encoding="utf-8"
                )
                tmp.write(content)
                tmp.close()
                fmt.print_success(f"✅ Rapor oluşturuldu (geçici: {tmp.name})")
                fmt.print_info("Kaydetmek için --output bayrağını kullanın.")
            else:
                # Markdown terminalde göster
                fmt.console.print(content)

        return 0
    except Exception as e:
        fmt.print_error(f"Rapor oluşturulamadı: {e}")
        return 1
