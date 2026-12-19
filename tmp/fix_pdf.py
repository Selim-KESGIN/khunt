#!/usr/bin/env python3
"""pdf_report.py: reportlab import'unu opsiyonel yap (lazy/optional).

Temiz venv testi (19 Ara) ModuleNotFoundError verdi: reportlab modul duzeyinde
import ediliyor ama pyproject dependency'si degil. Sar: try/except + sinif
kurulumunda acik hata. pdf-report komutu zaten 'reportlab is not installed'
mesajini basiyor — tasarimla tutarli.
"""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
DOSYA = KOK / "khunt" / "pdf_report.py"

BLOK_SON = 'SEV_COLORS = {"error": C_RED, "warning": C_YELLOW, "info": C_CYAN}'

GUARD = """    REPORTLAB_AVAILABLE = True
except ImportError:  # reportlab is an optional dependency (pdf extra)
    REPORTLAB_AVAILABLE = False
    colors = None
    (
        C_BG, C_PANEL, C_BORDER, C_TEXT, C_DIM, C_CYAN,
        C_GREEN, C_YELLOW, C_RED, C_ORANGE, C_WHITE,
    ) = (None,) * 11
    GRADE_COLORS: dict = {}
    SEV_COLORS: dict = {}
"""

INIT_GUARD = """        if not REPORTLAB_AVAILABLE:
            raise ImportError(
                "reportlab is not installed: pip install reportlab"
            )
"""


def main() -> int:
    satirlar = DOSYA.read_text(encoding="utf-8").splitlines(keepends=True)
    bas = next(
        i for i, s in enumerate(satirlar)
        if s.startswith("from reportlab.lib import colors")
    )
    son = next(
        i for i, s in enumerate(satirlar) if s.startswith("SEV_COLORS = ")
    )
    blok = satirlar[bas : son + 1]
    yeni = ["try:\n"]
    yeni += ["    " + s for s in blok]
    yeni.append(GUARD)
    govde = satirlar[:bas] + yeni + satirlar[son + 1 :]
    # __init__ guard
    for i, s in enumerate(govde):
        if s.strip() == "def __init__(self) -> None:":
            govde.insert(i + 1, INIT_GUARD)
            break
    DOSYA.write_text("".join(govde), encoding="utf-8")
    print("pdf_report.py duzenlendi")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
