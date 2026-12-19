"""CLI catalog testleri: her komutun --help'i calisir, --version ve exit kodlari.

    /home/gm/_python_313_venv/bin/python -m pytest tests/test_cli.py -q

Amac: 62 komutun import/argparse kirmasizligisini ve CI icin makine-dostu
cikis kodlarini otomatik dogrulamak (elle denetim aliskanligini kapatir).
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

KOK = Path(__file__).resolve().parent.parent
PY = sys.executable
KSCAN = [PY, str(KOK / "kscan_cli.py")]


def _calistir(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [*KSCAN, *args], capture_output=True, text=True, timeout=120, cwd=KOK
    )


def _komutlar() -> list[str]:
    sonuc = _calistir("--help")
    blok = re.search(r"\{([a-z][a-z0-9-]*(?:,[a-z0-9-]+)+)\}", sonuc.stdout)
    assert blok, "--help komut listesini uretmedi"
    return blok.group(1).split(",")


def test_komut_katalogu_zengin():
    """Katalog 60+ komut icermeli (dusme olmasin)."""
    assert len(_komutlar()) >= 60


@pytest.mark.parametrize("komut", _komutlar())
def test_her_komutun_help_kirmasiz(komut: str):
    sonuc = _calistir(komut, "--help")
    assert sonuc.returncode == 0, f"{komut} --help: {sonuc.stderr[:200]}"


def test_version_bayragi():
    sonuc = _calistir("--version")
    assert sonuc.returncode == 0
    assert "kscan" in sonuc.stdout


def test_bugs_yol_argumani_reddedilir():
    """bugs hedefi fonksiyon ADIDIR; yol verilirse CI gorecek sekilde 2."""
    sonuc = _calistir("bugs", "/olmayan/bir/yol")
    assert sonuc.returncode == 2


def test_full_scan_olmayan_yol_2_verir():
    sonuc = _calistir("full-scan", "/olmayan/bir/yol")
    assert sonuc.returncode == 2
