#!/usr/bin/env python3
"""i18n kalite pass 6: logging, metadata, metrics, output_formatter, owasp, patterns, perf, predictor, report, profiles, rag."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    '"""JSON format log handler — structured logging icin."""':
        '"""JSON-format log handler — for structured logging."""',
    'raise ImportError("Pydantic kurulu degil: pip install pydantic")':
        'raise ImportError("Pydantic is not installed: pip install pydantic")',
    '"""JSON formatinda metrikler (dashboard icin)."""':
        '"""Metrics in JSON format (for the dashboard)."""',
    "results: Her biri {score, text, file, start_line, ...}":
        "results: each entry has {score, text, file, start_line, ...}",
    '"[yellow]Sonuc bulunamadi.[/yellow]\\n" "Different a query deneyin veya daha fazla kod indexleyin.",':
        '"[yellow]No results found.[/yellow]\\n" "Try a different query or index more code.",',
    '"description": "Erisim kontrolu eksikligi veya hatali yetkilendirme",':
        '"description": "missing access control or faulty authorization",',
    '"""Bug listesini OWASP + CVSS ile zenginlestir."""':
        '"""Enrich the bug list with OWASP + CVSS."""',
    '"""Singleton: cls_name seviyesinde _instance + __new__ veya module-level instance."""':
        '"""Singleton: class-level _instance + __new__ or a module-level instance."""',
    "# Birden fazla class/cls_name referansi var mi?":
        "# Are there multiple class references?",
    "# Abstract-like: __init__ olmayan veya abstract metod iceren":
        "# Abstract-like: no __init__ or containing abstract methods",
    '"""Test dosyasi mi? (test_*.py veya */test/* pattern)"""':
        '"""Is this a test file? (test_*.py or */test/* pattern)"""',
    "- ResultCache: Analysis sonuclarini TTL ile cache'ler":
        "- ResultCache: caches analysis results with a TTL",
    "Bellek usage: max_size ile sinirli (LRU eviction).":
        "Memory usage: bounded by max_size (LRU eviction).",
    '"""Independent analizorleri thread pool ile paralel runs.':
        '"""Run independent analyzers in parallel with a thread pool.',
    "test_coverage: float = 0.0  # 1 = hic test none":
        "test_coverage: float = 0.0  # 0 = no tests at all",
    '"""Function icin tum risk faktorlerini cikar (Faz 3.2: gercek git verisi)."""':
        '"""Extract all risk factors for a function (Phase 3.2: real git data)."""',
    '"""Tek function icin risk tahmini."""':
        '"""Risk estimate for a single function."""',
    "fast: True ise git analizini skip (web icin fast mode).":
        "fast: if True, skip git analysis (fast mode for the web).",
    "# fast modda: tum functions degil, ilk 100'u tara":
        "# in fast mode: scan only the first 100 functions, not all",
    "- HTML: Tam sayfa, CSS ile stillendirilmis, baskilabilir":
        "- HTML: full page, CSS-styled, printable",
    "- JSON: CI/CD entegrasyonu icin": "- JSON: for CI/CD integration",
    "Her proje icin ayri index, metadata ve config saklar.":
        "Stores a separate index, metadata and config per project.",
    "Her proje icin ayri indeks, metadata ve yapilandirma.":
        "A separate index, metadata and configuration per project.",
    "Her analysis turu icin optimize edilmis prompt sablonlari:":
        "Prompt templates optimized for each analysis type:",
    '"""Template render edip LLM cagrisi icin prepare.':
        '"""Render the template and prepare it for the LLM call.',
    "Dependency Injection ile baslangic:":
        "Initialization via dependency injection:",
    "# Paylasimli referanslar (DI ile enjekte edilen objelerle uyumlu)":
        "# Shared references (compatible with objects injected via DI)",
    '"""RAG icin zenginlestirilmis baglam saglar.':
        '"""Provides enriched context for RAG.',
    "Her function icin:": "For each function:",
    '"""A function icin tum zengin baglami topla."""':
        '"""Collect all rich context for a function."""',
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
