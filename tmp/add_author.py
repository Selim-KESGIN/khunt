#!/usr/bin/env python3
"""Modül docstring'lerine yazar satırı ekler: Author: Selim Keskin.

Hedefler: khunt_cli.py + khunt/__init__.py + khunt/*.py (üst seviye
algoritma modülleri) + khunt/cli/cli_main.py + khunt/entry.py.
Docstring'i olmayan ya da zaten "Selim Keskin" içeren dosya atlanır.
"""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
AUTH = "Author: Selim Keskin"

HEDEFLER = [
    KOK / "khunt_cli.py",
    *sorted((KOK / "khunt").glob("*.py")),
    KOK / "khunt" / "cli" / "cli_main.py",
]


def ekle(dosya: Path) -> bool:
    """Modül docstring'inin sonuna yazar satırı ekler; eklediyse True."""
    metin = dosya.read_text(encoding="utf-8")
    bas = metin.find('"""')
    if bas == -1:
        return False
    son = metin.find('"""', bas + 3)
    if son == -1:
        return False
    govde = metin[bas:son]
    if "Selim Keskin" in govde:
        return False
    govde = govde.rstrip("\n")
    metin = metin[:bas] + govde + "\n\n" + AUTH + "\n" + metin[son:]
    dosya.write_text(metin, encoding="utf-8")
    return True


def main() -> int:
    eklenen = 0
    atlanan = []
    for dosya in HEDEFLER:
        if not dosya.exists():
            atlanan.append(f"{dosya.name} (yok)")
            continue
        if ekle(dosya):
            eklenen += 1
        else:
            atlanan.append(dosya.name)
    print(f"docstring'e eklenen: {eklenen}")
    print(f"atlanan: {', '.join(atlanan) if atlanan else '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
