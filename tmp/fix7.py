#!/usr/bin/env python3
"""i18n kalite pass 7: rag_engine, ranker, refactor, repl, report, resource_analyzer, retriever, reviewer, rule_chain."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    '"""Birden fazla function icin zengin baglam summary."""':
        '"""Rich context summary for multiple functions."""',
    "Kullanici feedbacki ile search sonuclarini iyilestirir.":
        "Improves search results using user feedback.",
    "- Dosya weight (hangi files daha many ise yariyor)":
        "- File weight (which files are more useful)",
    "Basit ama etkili: kullanici hangi sonuclari begendiyse":
        "Simple but effective: whichever results the user liked",
    '"""Birden fazla sonucu toplu isaretle."""':
        '"""Mark multiple results in bulk."""',
    "query: Orijinal query (keyword boost icin).":
        "query: the original query (for keyword boost).",
    "- reduce_params:  Parametre sayisini azalt (dataclass ile)":
        "- reduce_params:  reduce the parameter count (with a dataclass)",
    "- add_docstring:  Missing docstring icin taslak":
        "- add_docstring:  draft for a missing docstring",
    "Her biri icin before/after kod ornegi ve description uretir.":
        "Produces before/after code examples and a description for each.",
    '"""A function icin tum refactoring onerilerini uret."""':
        '"""Produce all refactoring suggestions for a function."""',
    "veya:": "or:",
    "ask <question>         RAG: ara + LLM ile answer":
        "ask <question>         RAG: search + answer with the LLM",
    "- JSON (CI/API icin)": "- JSON (for CI/API)",
    "- HTML (goruntuleme icin)": "- HTML (for viewing)",
    "# Yol changed mi veya file modifikasyon zamani guncellendi mi?":
        "# Has the path changed or the file's modification time been updated?",
    '"""Asenkron olarak metadata istatistiklerini aiofiles ile okuyup hesaplar."""':
        '"""Reads and computes metadata statistics asynchronously with aiofiles."""',
    'logger.warning("psutil paketi kurulu degil. pip install psutil")':
        'logger.warning("the psutil package is not installed. pip install psutil")',
    'logger.debug("ResourceAnalyzer devre disi. " "Active etmek icin: export RESOURCE_ANALYZER_ENABLED=true")':
        'logger.debug("ResourceAnalyzer disabled. " "To enable: export RESOURCE_ANALYZER_ENABLED=true")',
    'logger.warning("psutil yuklu degil — ResourceAnalyzer pasif")':
        'logger.warning("psutil is not installed — ResourceAnalyzer inactive")',
    '"""Dekorator: function ResourceAnalyzer ile sarar.':
        '"""Decorator: wraps a function with the ResourceAnalyzer.',
    '"""Manuel ornekleme step (batch donguleri icin)."""':
        '"""Manual sampling step (for batch loops)."""',
    '"multiprocessing.Pool(maxtasksperchild=1) veya "':
        '"use multiprocessing.Pool(maxtasksperchild=1) or "',
    '"her batch sonunda subprocess ile temiz bellek field"':
        '"a clean memory state via a subprocess at the end of each batch"',
    '"veya islemleri daha kucuk parcalara bolun."':
        '"or split the operations into smaller pieces."',
    'logger.warning("redis paketi kurulu degil: pip install redis")':
        'logger.warning("the redis package is not installed: pip install redis")',
    "Her function ve file icin:": "For each function and file:",
    "YAML/JSON tabanli chain rules ile cross-analyzer tespit.":
        "Cross-analyzer detection with YAML/JSON-based chained rules.",
    "Birden fazla analizor sonucunu combining rule zincirleri:":
        "Rule chains that combine results from multiple analyzers:",
    "field: str  # dot.notasyon ile field (details.total_bugs)":
        "field: str  # field in dot notation (details.total_bugs)",
    '"""Birden fazla condition birlestigi rule."""':
        '"""A rule where multiple conditions are combined."""',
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
