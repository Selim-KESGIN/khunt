"""backup — Project backup command."""

import argparse
import datetime
import logging
import tarfile
from pathlib import Path
from typing import Optional

from output_formatter import OutputFormatter

logger = logging.getLogger(__name__)


def cmd_backup(args: "argparse.Namespace") -> int:
    """Proje dizinini sıkıştırıp zaman damgası ile yedekler."""

    fmt = OutputFormatter()

    # Hedef yedekleme dizini
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Kaynak dizin (proje dizini)
    source_dir = Path(args.source_dir).resolve()
    if not source_dir.exists() or not source_dir.is_dir():
        fmt.print_error(f"Kaynak dizin bulunamadı: {source_dir}")
        return 1

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file_path = output_dir / f"code_rag_pro_{timestamp}.tar.gz"

    fmt.print_info(f"Yedekleme yapılıyor: {source_dir} -> {backup_file_path}")

    try:
        # Gereksiz/büyük dosyaları ve dizinleri filtrele
        exclude_names = {
            "__pycache__",
            ".git",
            ".pytest_cache",
            ".venv",
            "venv",
            "node_modules",
            "dist",
            "build",
            ".cache",
            ".next",
        }

        def filter_func(tarinfo: tarfile.TarInfo) -> Optional[tarfile.TarInfo]:
            name = Path(tarinfo.name).name
            if name in exclude_names:
                return None
            if name.endswith(".faiss"):
                return None
            return tarinfo

        with tarfile.open(backup_file_path, "w:gz") as tar:
            tar.add(source_dir, arcname=source_dir.name, filter=filter_func)

        fmt.print_success(f"Yedekleme başarıyla tamamlandı: {backup_file_path}")
        return 0
    except Exception as e:
        logger.debug(f"Backup error: {e}", exc_info=True)
        fmt.print_error(f"Yedekleme sırasında hata oluştu: {e}")
        return 1
