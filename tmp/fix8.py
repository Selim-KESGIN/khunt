#!/usr/bin/env python3
"""i18n kalite pass 8: rule_chain, sarif_export, scripts, self_consistency, self_perfect, server."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    'logic: str = "AND"  # AND (tum conditions) veya OR (any biri)':
        'logic: str = "AND"  # AND (all conditions) or OR (any one)',
    '"""dot.notasyon ile nested dict\'ten value al."""':
        '"""Get a value from a nested dict using dot notation."""',
    "GitHub Code Scanning, CI kapilari ve IDE entegrasyonlari icin.":
        "For GitHub Code Scanning, CI gates and IDE integrations.",
    "Other sekiller sessizce skipped (error degil — known cekirdek korunur).":
        "Other shapes are silently skipped (not an error — the known core is preserved).",
    "# Relative URI using bulgular uriBaseId=ROOT ile cozulur;":
        "# Findings use relative URIs resolved with uriBaseId=ROOT;",
    "Running analizorun import error others does not affect (her biri try/except).":
        "A running analyzer's import error does not affect the others (each has try/except).",
    '"""Target dosyadan AST ile function/cls_name chunk\'lari cikar (BugScanner icin)."""':
        '"""Extract function/class chunks from the target file via the AST (for BugScanner)."""',
    "Same koda birden fazla LLM suggestion taking konsensus finds.":
        "Sends the same code to the LLM multiple times and finds a consensus.",
    "1. Same kodu n=3 kez LLM'e gonder (different temperature ile)":
        "1. Send the same code to the LLM n=3 times (with different temperatures)",
    "2. Suggestions string + AST similarity ile karsilastir":
        "2. Compare the suggestions by string + AST similarity",
    '"""Self-consistency ile guvenilir refaktoring suggestions."""':
        '"""Reliable refactoring suggestions via self-consistency."""',
    '"""Self-consistency ile refaktoring suggestion uret.':
        '"""Produce a refactoring suggestion via self-consistency.',
    'print("⚠️ Modelden invalid veya degismeyen kod dondu.")':
        'print("⚠️ The model returned invalid or unchanged code.")',
    "IDE/CI entegrasyonu icin tum analysis endpoint'leri.":
        "All analysis endpoints for IDE/CI integration.",
    "veya:": "or:",
    'description="JWT token ile kimlik dogrulama. API key olarak X-API-Key header veya Bearer JWT token kullanilir.",':
        'description="Authenticate with a JWT token. Use the X-API-Key header or a Bearer JWT token as the API key.",',
    '"""Application state — FastAPI app.state ile yonetilir."""':
        '"""Application state — managed via FastAPI app.state."""',
    '"""FastAPI Depends ile ServiceRegistry enjeksiyonu (FAZ 4.1)."""':
        '"""ServiceRegistry injection via FastAPI Depends (phase 4.1)."""',
    'description="JSON formatinda metrikler — dashboard entegrasyonu icin.",':
        'description="Metrics in JSON format — for dashboard integration.",',
    '"""JSON formatinda metrikler — dashboard entegrasyonu icin."""':
        '"""Metrics in JSON format — for dashboard integration."""',
    'description="BM25 + FAISS hibrit search. method: hybrid, vector veya bm25.",':
        'description="BM25 + FAISS hybrid search. method: hybrid, vector or bm25.",',
    'description="Search sonucu icin feedback (useful/not-useful). Ranker ogrenir.",':
        'description="Feedback for a search result (useful/not-useful). The ranker learns.",',
    'description="Kod tabani report. Query: fmt (json veya markdown).",':
        'description="Codebase report. Query: fmt (json or markdown).",',
    'description="Orjinal kod ile suggested kod between validasyon.",':
        'description="Validation between the original code and the suggested code.",',
    'description="Function icin tam gozdelendirilmis analysis konteksti. Path: func_name.",':
        'description="Fully instrumented analysis context for a function. Path: func_name.",',
    'description="Cross-analyzer ile function analysis. Path: func_name.",':
        'description="Function analysis via cross-analyzers. Path: func_name.",',
    'description="En problemli functions cross-analyze ile. Query: top_n.",':
        'description="Most problematic functions via cross-analysis. Query: top_n.",',
    'description="Custom rule chain ile function degerlendirme. Path: func_name.",':
        'description="Function evaluation with a custom rule chain. Path: func_name.",',
    'description="Proje dizinini FAISS + BM25 ile indexler. Body: path, incremental.",':
        'description="Index the project directory with FAISS + BM25. Body: path, incremental.",',
    'description="A function veya \'all\' icin refactoring suggestions. target=all tum projeyi scans.",':
        'description="Refactoring suggestions for a function or \'all\'. target=all scans the whole project.",',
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
