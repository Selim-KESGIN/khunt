#!/usr/bin/env python3
"""i18n kalite pass 10 (son): kalan 10 satir + server.py:1462 kacis hatasi."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    "- resource_analyzer: runtime snapshot gerektirir; snapshot yoksa not verilir.":
        "- resource_analyzer: requires a runtime snapshot; noted when none exists.",
    "- custom_rule_engine: ozel rule dosyasi gerektirir; yoksa not verilir.":
        "- custom_rule_engine: requires a custom rule file; noted when none exists.",
    '# Bulgular "bugs" key altinda: SARIF/baseline/strictness otomatik alir.':
        '# Findings live under the "bugs" key: SARIF/baseline/strictness pick them up automatically.',
    'f"  Bulgu: {r[\'findings_count\']} adet",':
        'f"  Findings: {r[\'findings_count\']}",',
    '"""Tek bulguyu SARIF result sekillerine normalize et."""':
        '"""Normalize a single finding into SARIF result shapes."""',
    '("bug_scan", "Bug scan yapiliyor..."),':
        '("bug_scan", "running bug scan..."),',
    '("code_review", "Code review yapiliyor..."),':
        '("code_review", "running code review..."),',
    'description="LLM connection state, index yuklu mu, yapilandirma bilgisi.",':
        'description="LLM connection state, whether the index is loaded, and configuration info.",',
    '"""Tek bulgudan 1-9 guven seviyesi hesapla."""':
        '"""Compute a confidence level of 1-9 from a single finding."""',
    'logger.info("Index bulunamadi, ilk indexleme yapiliyor...")':
        'logger.info("index not found, running first indexing pass...")',
    'description="Produces a test template for a function or \'all\\.","':
        'description="Produces a test template for a function or \'all\".",',
}


def main() -> int:
    degisen = 0
    for dosya in sorted((KOK / "kscan").rglob("*.py")):
        if "__pycache__" in str(dosya):
            continue
        satirlar = dosya.read_text(encoding="utf-8").splitlines(keepends=True)
        eski = list(satirlar)
        for i, satir in enumerate(satirlar):
            son = satir.rstrip("\n")
            anahtar = son.strip()
            if anahtar in DUSCELTME:
                girinti = len(son) - len(son.lstrip())
                satirlar[i] = " " * girinti + DUSCELTME[anahtar] + "\n"
        if satirlar != eski:
            dosya.write_text("".join(satirlar), encoding="utf-8")
            degisen += 1
    print(f"dosya degisti: {degisen}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
