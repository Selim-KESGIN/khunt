#!/usr/bin/env python3
"""i18n kalite pass 9 (son dilim): server, strictness, testgen, validator, vector_store, watch, web_routes, xref."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    'description="A function veya \'all\' icin test sablonu uretir.",':
        'description="Produces a test template for a function or \'all\.",',
    'return GenericResponse(success=False, message="psutil kurulu degil")':
        'return GenericResponse(success=False, message="psutil is not installed")',
    'description="Kod tabani icin otomatik dokumantasyon uretir.",':
        'description="Generates automatic documentation for the codebase.",',
    "Her bulgu a 1-9 guven seviyesi alir; --strictness N ile yalniz >=N":
        "Each finding gets a confidence level from 1-9; with --strictness N only >=N",
    "9  error + high risk (CVSS>=9 veya CWE etiketli)":
        "9  error + high risk (CVSS>=9 or CWE-tagged)",
    "Her function icin:": "For each function:",
    "- Her public function icin en little 2 test":
        "- At least 2 tests for each public function",
    '"""Tek function icin test taslagi uret."""':
        '"""Produce a test draft for a single function."""',
    '"""A dosyadaki tum functions icin test dosyasi."""':
        '"""A test file for all functions in a file."""',
    '"""Tum proje icin test files create."""':
        '"""Create test files for the whole project."""',
    '"""Tek function icin test kodu uret."""':
        '"""Produce test code for a single function."""',
    "# /, * veya empty degerleri skip (Python 3 positional-only / keyword-only isaretleri)":
        "# skip /, * or empty values (Python 3 positional-only / keyword-only markers)",
    "# Parantez gruplarini koruyarak virgule gore bol (nested type hintler icin)":
        "# split on commas while preserving parenthesis groups (for nested type hints)",
    "# Test icinde cagrilan function adlarini bul":
        "# find the function names called inside the test",
    "file_imports: Dosyanin import lines (missing import kontrolu icin).":
        "file_imports: the file's import lines (for the missing-import check).",
    "# Import'lari suggested_code'a add (validator izole test ettigi icin)":
        "# add the imports to suggested_code (the validator tests in isolation)",
    '"""Birden fazla suggestion toplu dogrula."""':
        '"""Validate multiple suggestions in bulk."""',
    '"""AST parse ile syntax kontrolu."""':
        '"""Syntax check via AST parsing."""',
    '"""Suggested kodda orijinalden DAHA FAZLA bug var mi?"""':
        '"""Does the suggested code have MORE bugs than the original?"""',
    "RTX 5090'da: GPU FAISS ~10x daha fast search.":
        "On the RTX 5090: GPU FAISS searches ~10x faster.",
    '"""FAISS index create (Flat veya IVF).':
        '"""Create a FAISS index (Flat or IVF).',
    '"faiss kurulu degil. Kurun: pip install faiss-gpu  (GPU icin)\\n"':
        '"faiss is not installed. Install it: pip install faiss-gpu  (for GPU)\\n"',
    '"veya: pip install faiss-cpu  (CPU fallback)"':
        '"or: pip install faiss-cpu  (CPU fallback)"',
    "Her biri: {file, chunk_idx, start_line, end_line,":
        "Each entry: {file, chunk_idx, start_line, end_line,",
    '"""FAISS index\'i diska author (filelock ile)."""':
        '"""Write the FAISS index to disk (with filelock)."""',
    'logger.error("faiss kurulu degil, kaydedilemedi")':
        'logger.error("faiss is not installed, could not save")',
    '"""Metadata JSON\'u diska author (filelock ile)."""':
        '"""Write the metadata JSON to disk (with filelock)."""',
    'logger.error("faiss kurulu degil, could not be loaded")':
        'logger.error("faiss is not installed, could not be loaded")',
    'logger.warning(f"FAISS dosyasi invalid veya empty: {ip} (vector katmani closed)")':
        'logger.warning(f"FAISS file is invalid or empty: {ip} (vector layer closed)")',
    'logger.error("watchdog kurulu degil. pip install watchdog")':
        'logger.error("watchdog is not installed. pip install watchdog")',
    'logger.info("Degisiklikleri bekliyor... (Ctrl+C ile durdurun)")':
        'logger.info("waiting for changes... (stop with Ctrl+C)")',
    "Web Routes — Tum kod analysis functions icin web arayuzu.":
        "Web Routes — a web UI for all code-analysis functions.",
    "Her biri {file, function_name, start_line, ...} olan liste.":
        "A list where each entry has {file, function_name, start_line, ...}.",
    "Her biri {file, imports, ...} olan liste.":
        "A list where each entry has {file, imports, ...}.",
    '"""Bu function veya cls_name nerede tanimlanmis?':
        '"""Where is this function or class defined?',
    "name: Function veya cls_name name.": "name: the function or class name.",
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
