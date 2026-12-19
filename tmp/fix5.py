#!/usr/bin/env python3
"""i18n kalite pass 5: indexer, insights, legal_analyzer, llm_client, logging_config."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    "# Regex chunker (AST olmayan diller icin) — code_parser.py'dan import":
        "# Regex chunker (for non-AST languages) — imported from code_parser.py",
    "parallel: True ise multiprocessing ile paralel indexleme":
        "parallel: if True, index in parallel with multiprocessing",
    "# byte-deterministik kalmasi (cache key) icin file listesi siralaniyor":
        "# the file list is sorted to stay byte-deterministic (cache key)",
    "_index None ise hic vector yazilmamistir; metadatasiyla BM25":
        "If _index is None, no vectors were written; with its metadata, BM25",
    "hic search katmani kalmaz.": "leaves no search layer behind.",
    '"""Dosyalari multiprocessing ile paralel isle ve embed et."""':
        '"""Process and embed files in parallel with multiprocessing."""',
    '"""A dosyayi parse et (ayri process icin)."""':
        '"""Parse a single file (for a separate process)."""',
    'logger.info(f"  Paralel indexleme: {num_workers} isci ile {len(files_to_index)} file")':
        'logger.info(f"  parallel indexing: {len(files_to_index)} files with {num_workers} workers")',
    "- Medium hotspot: karmasik VEYA many bagimli → dikkat edilmeli":
        "- Medium hotspot: complex OR many dependencies → worth attention",
    '"""Hic cagrilmayan public functions bul (olasi olu kod)."""':
        '"""Find public functions that are never called (possible dead code)."""',
    '"""Complexity trend analysis — zaman icinde komplekslik artiyor mu azaliyor mu?':
        '"""Complexity trend analysis — is complexity rising or falling over time?',
    "Gercek trend icin git_intel entegrasyonu gerekir.":
        "Real trends require git_intel integration.",
    '"""Tum functions icin trend summary."""':
        '"""Trend summary for all functions."""',
    "- Invalid/yururlukten kalkan mevzuat citations (opsiyonel DB ile)":
        "- Invalid/repealed regulatory citations (with an optional DB)",
    '"Kisisel veri kodda hardcoded olmamali. " "Cevre var veya vault kullanin."':
        '"Personal data must not be hardcoded in code. " "Use an environment variable or a vault."',
    "DeepSeek-Coder-V2-Lite-Instruct ile kod uretimi.":
        "Code generation with DeepSeek-Coder-V2-Lite-Instruct.",
    "# OpenAI client (vLLM ile uyumlu)": "# OpenAI client (vLLM-compatible)",
    "vLLM, OpenAI API ile birebir uyumlu a HTTP API sunar.":
        "vLLM serves an HTTP API fully compatible with the OpenAI API.",
    '"""OpenAI client\'i baslat (connection pooling ile).':
        '"""Start the OpenAI client (with connection pooling).',
    'logger.warning("openai paketi kurulu degil. pip install openai")':
        'logger.warning("the openai package is not installed. pip install openai")',
    '"""HTTPX client create (connection pooling ile)."""':
        '"""Create an HTTPX client (with connection pooling)."""',
    '"""Retry + backoff ile function cagir.':
        '"""Call a function with retry + backoff.',
    '"""Kod sorusunu context ile together LLM\'e gonder.':
        '"""Send a code question together with its context to the LLM.',
    'return "[LLM ASKIYADA] LLM_DISABLED=1 ayari ile askiya alindi."':
        'return "[LLM SUSPENDED] suspended because LLM_DISABLED=1 is set."',
    '"veya:\\n"': '"or:\\n"',
    "# Reasoning modeller (MoE/DeepSeek-R1/Qwopus) icin:":
        "# For reasoning models (MoE/DeepSeek-R1/Qwopus):",
    "# Content'in empty kalmamasi icin 2x token ayir.":
        "# Reserve 2x tokens so content does not end up empty.",
    "# Retry + backoff ile LLM call": "# LLM call with retry + backoff",
    "# Reasoning model: content bossa veya reasoning varsa,":
        "# Reasoning model: if content is empty or reasoning exists,",
    "# JSON format ile:": "# With JSON format:",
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
