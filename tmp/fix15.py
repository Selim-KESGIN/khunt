#!/usr/bin/env python3
"""i18n pass 15 (son 26): kalan satirlar — hedef: beki 0 ihlal."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    '"""SARIF 2.1.0 disari — full-scan raporunu standart forma cevirir.':
        '"""SARIF 2.1.0 export — converts the full-scan report to the standard format.',
    '"""\'/a/b.py:85\' -> (\'/a/b.py\', 85); line yoksa 0."""':
        '"""\'/a/b.py:85\' -> (\'/a/b.py\', 85); 0 when no line."""',
    "# Proje kokundeki (file seviyesi olmayan) bulgularda relative URI empty kalir;":
        "# For findings at the project root (not file-level) the relative URI stays empty;",
    "- OWASPScanner      (OWASP Top 10; BugScanner ciktilari uzerinde)":
        "- OWASPScanner      (OWASP Top 10; over BugScanner output)",
    "# OWASP: BugScanner ciktilari uzerinde (post-processor)":
        "# OWASP: over BugScanner output (post-processor)",
    '"""LLM yanitindan kod blogunu cikar."""':
        '"""Extract the code block from the LLM response."""',
    'description="Uygulama health statusnu, LLM, Redis ve Tracing durumunu dondurur.",':
        'description="Returns the application health status, LLM, Redis and Tracing state.",',
    'description="Self-perfect iyilestirme islemini arka planda baslatir.",':
        'description="Starts the self-perfect improvement job in the background.",',
    'description="Domain plugin listesi ve durumlari.",':
        'description="List of domain plugins and their states.",',
    'description="Active rule zincirini ve rule listesini dondurur.",':
        'description="Returns the active rule chain and the rule list.",',
    '"""Gecmis risk skorlarini yukle ve Bayesian prior hesapla."""':
        '"""Load past risk scores and compute the Bayesian prior."""',
    "properties.confidence eksikse finding korunur (old reports uyum).":
        "When properties.confidence is missing the finding is kept (compat with old reports).",
    "- Docstring'ten anlamli test isimleri":
        "- Meaningful test names derived from docstrings",
    '"""Bagimliliklardan mock fixture suggestions."""':
        '"""Mock fixture suggestions from the dependencies."""',
    '"""LLM refaktoring onerilerini dogrulama motoru."""':
        '"""Validation engine for LLM refactoring suggestions."""',
    '"""Refaktoring onerisini tum kontrollerden gecir.':
        '"""Run a refactoring suggestion through all checks.',
    "return True  # Error durumunda false positive verme":
        "return True  # do not raise false positives on errors",
    '"""Suggested kodda missing import var mi? Orijinal kodda used isimleri referans al."""':
        '"""Are there missing imports in the suggested code? Uses names from the original code."""',
    "# Orijinal kodda used tum isimleri topla (bunlar zaten import edilmis)":
        "# collect all names used in the original code (they are already imported)",
    "# Suggested kodda used new isimleri bul":
        "# find the new names used in the suggested code",
    '"""Vektorleri ve metadata\'lari add.':
        '"""Add vectors and metadata.',
    '"""En yakin vektorleri ara.': '"""Search for the nearest vectors.',
    "# FAISS index (vector yoksa file yazilmasin: LLM'siz modda _index None kalir)":
        "# FAISS index (do not write the file without vectors: _index stays None in LLM-free mode)",
    '"""Same bagimliliklari paylasan similar functions bul.':
        '"""Find functions that share the same dependencies.',
    '"""A chunk\'in ozetini cikar."""': '"""Summarize a chunk."""',
    '"""Refactoring Validator — LLM onerilerini dogrular.':
        '"""Refactoring Validator — validates LLM suggestions.',
}


def main() -> int:
    degisen = 0
    for dosya in sorted((KOK / "khunt").rglob("*.py")):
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
