#!/usr/bin/env python3
"""i18n pass 14: kalan 66 satirin ilk 40'i (legal_analyzer -> rule_chain)."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    '"Veri processing sureclerinin KVKK/GDPR uyumlu oldugundan emin olun. "':
        '"Make sure the data processing steps are KVKK/GDPR compliant. "',
    'f"{pii_count} PII sorunu ({pii_errors} kritik). "':
        'f"{pii_count} PII issues ({pii_errors} critical). "',
    'logger.info("LLM_DISABLED=1 — LLM askiya alindi")':
        'logger.info("LLM_DISABLED=1 — LLM suspended")',
    '"""Kullanici sorgusunu prompt injection ve tehlikeli kod kaliplarindan arindirir."""':
        '"""Sanitizes a user query against prompt injection and dangerous code patterns."""',
    "# Content bossa, reasoning'i answer olarak kullan":
        "# When content is empty, use the reasoning as the answer",
    "# Fazla uzunsa kisalt": "# Shorten when too long",
    "# HELP ve TYPE aciklamalari": "# HELP and TYPE descriptions",
    '"""Sistem durumunu yazdir."""': '"""Print the system status."""',
    "Guvenlik aciklarini OWASP kategorilerine gore siniflandirir,":
        "Classifies security vulnerabilities by OWASP categories,",
    '"description": "Kimlik dogrulama ve oturum yonetimi hatalari",':
        '"description": "authentication and session management failures",',
    '"""CVSS skorundan severity belirle."""':
        '"""Determine the severity from a CVSS score."""',
    "Same function tekrar analizini onler.":
        "Prevents re-analyzing the same function.",
    '"""Risk skorunu seviyeye cevir."""':
        '"""Map the risk score to a level."""',
    '"""Active projenin skorunu dondur."""':
        '"""Return the score of the active project."""',
    '"""Kullanici girdisini prompt injection\'a karsi kontrol et.':
        '"""Check user input against prompt injection.',
    "Temizlenmis query (boyle a tehdit yoksa orijinal).":
        "The sanitized query (the original when no threat is present).",
    '"""LLM yanitindan JSON cikarmaya calis (many asamali fallback)."""':
        '"""Try to extract JSON from the LLM response (multi-stage fallback)."""',
    "- JSON parse edilebiliyor mu? (JSON bekleniyorsa)":
        "- Is the JSON parseable? (when JSON is expected)",
    '"""Mevcut template isimlerini listele."""':
        '"""List the available template names."""',
    '2. Sonuclardan birini "faydali" isaretler':
        '2. The user marks one of the results as "useful"',
    "3. Sistem o chunk'in ozelliklerini ogrenir":
        "3. The system learns the features of that chunk",
    '"""Sonuclari ogrenilmis agirliklarla again sirala.':
        '"""Re-rank the results with the learned weights.',
    '"""Metinden key kelimeleri cikar."""':
        '"""Extract keywords from the text."""',
    "Reviewer tarafindan tespit edilen sorunlara karsi aksiyon alinabilir":
        "Produces actionable suggestions for issues found by the reviewer",
    '"""LLM yanitindan RefactorSuggestion listesi cikarir."""':
        '"""Extract a list of RefactorSuggestion from the LLM response."""',
    'explanation="PEP8: function isimleri snake_case olmalidir.",':
        'explanation="PEP8: function names must be snake_case.",',
    '"""Function imzasindan parametre isimlerini cikar."""':
        '"""Extract parameter names from a function signature."""',
    '"""Kullanici sorgusunu prompt injection\'a karsi kontrol eder."""':
        '"""Checks a user query against prompt injection."""',
    "Tek komutla tum analizleri combining kapsamli report.":
        "A comprehensive report that combines all analyses in one command.",
    "Tum analysis modullerini sirayla cagirir,":
        "Calls all analysis modules in order,",
    '"""Cache durumunun valid olup olmadigini kontrol eder."""':
        '"""Checks whether the cache state is valid."""',
    "# Digerleri senkron cagirilir (CPU-bound)":
        "# The rest are called synchronously (CPU-bound)",
    "Feature Toggle: RESOURCE_ANALYZER_ENABLED=true degilse sifir overhead.":
        "Feature toggle: zero overhead unless RESOURCE_ANALYZER_ENABLED=true.",
    "# Feature toggle: enabled degilse sifir overhead":
        "# Feature toggle: zero overhead when disabled",
    '"""Anlik sistem durumunu save."""': '"""Save the current system state."""',
    '"Paralel islemeyi gozden gecirin. "':
        '"Review the parallel processing. "',
    "- Missing docstring (public fonksiyonlarda)":
        "- Missing docstring (on public functions)",
    "Esik Degerleri (Faz 2.2 — sektor benchmark: Google, Microsoft):":
        "Threshold values (Phase 2.2 — industry benchmarks: Google, Microsoft):",
    "# Faz 2.2: Sektor benchmark esik degerleri (Google, Microsoft internal)":
        "# Phase 2.2: industry benchmark thresholds (Google, Microsoft internal)",
    "# Built-in rule zincirleri": "# Built-in rule chains",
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
