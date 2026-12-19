#!/usr/bin/env python3
"""i18n kalite pass 4: custom_rule_engine, depgraph, embedder, full_scan, git_intel, hybrid_searcher, impact."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    "- composite: birden fazla alt rule AND/OR birlestirimi":
        "- composite: an AND/OR combination of multiple sub-rules",
    "Dependency Graph Engine — Rich Tree + networkx ile dependency analysis.":
        "Dependency Graph Engine — dependency analysis with Rich Tree + networkx.",
    "Rich Tree ile ASCII gorunumu:": "ASCII rendering with Rich Tree:",
    "BGE-M3 (varsayilan) veya any a sentence-transformers modeli.":
        "BGE-M3 (default) or any sentence-transformers model.",
    "Kod ve query icin different instruction prefix'leri uygulanir.":
        "Different instruction prefixes are applied for code and queries.",
    "# Symlink kontrolu: resolved yolu ile orijinal yolu karsilastir":
        "# Symlink check: compare the resolved path with the original path",
    "ZATEN GPU'da active — yenisini yukleme, HTTP ile kullan)":
        "ALREADY ACTIVE on the GPU — do not load a second copy, use it over HTTP)",
    "Chunk vektorleri (model_tag|icerik) hash'i ile `data/embed_cache.npy` +":
        "Chunk vectors are cached by (model_tag|content) hash in `data/embed_cache.npy` +",
    "# Key var ama vector none — tutarsiz, sifirla":
        "# Key exists but the vector is None — inconsistent, reset",
    "- owasp_scanner: bug_scanner output pipeline icinde verilir.":
        "- owasp_scanner: fed inside the bug_scanner output pipeline.",
    "+ neden olarak doner (sessiz 0 degil).":
        "+ returns with a reason (not a silent 0).",
    "- domain_plugin: analizor degil, analizorler icin framework; report'da not.":
        "- domain_plugin: not an analyzer, a framework for analyzers; noted in the report.",
    '"""Calistirilamayan analizor (neden raporlanir; sessiz 0 degil)."""':
        '"""An analyzer that could not run (reported with a reason; not a silent 0)."""',
    "running process icinde related analyzer tarafindan diskten okunur. Module":
        "read from disk by the relevant analyzer inside the running process. It must be",
    "seviyesinde tanimli olmasi ProcessPoolExecutor ile transfer icindir.":
        "defined at module level for transfer via ProcessPoolExecutor.",
    "# Cache: metadata icerik hash'i ile with key (kod degisirse otomatik valid kisilir)":
        "# Cache: keyed by metadata content hash (auto-invalidated when code changes)",
    "# Bulgu none = temiz sonuc, error degil (pipeline dogru calisti).":
        "# No findings = clean result, not an error (the pipeline ran correctly).",
    "# E6: YAML rule kitapligi — rules kod degil veri.":
        "# E6: YAML rule library — rules are data, not code.",
    'return _fail(f"target proje git deposu degil ({e.__class__.__name__})")':
        'return _fail(f"target project is not a git repository ({e.__class__.__name__})")',
    '"LLM closed + target bazli komut (3x LLM oylamasi) — `self-consistency <target>` ile"':
        '"LLM off + target-based command (3x LLM voting) — run via self-consistency <target>"',
    "# gore (dict/JSON sirali). sorted() YASAK: hash order zamana bagli degil,":
        "# order (dict/JSON insertion order). sorted() is FORBIDDEN: hash order must not depend on time,",
    '"""Tek analizori skip kontrolu + error yakalama ile runs."""':
        '"""Run a single analyzer with skip checks and error capture."""',
    "GitPython ile repo uzerinde:": "On the repository with GitPython:",
    'raise ImportError("GitPython kurulu degil. pip install GitPython")':
        'raise ImportError("GitPython is not installed. pip install GitPython")',
    "BM25 keyword search ile FAISS vector aramasini Reciprocal Rank":
        "Combines BM25 keyword search and FAISS vector search via Reciprocal Rank",
    "Fusion (RRF) ile combines.": "Fusion (RRF).",
    "RRF (Reciprocal Rank Fusion) ile iki ranking combines.":
        "Combines two rankings via RRF (Reciprocal Rank Fusion).",
    "Dosya yolu + baslangic line eslesmesi ile.":
        "By matching file path + start line.",
    "[from_func, intermediate, ..., to_func] veya None.":
        "[from_func, intermediate, ..., to_func], or None.",
    '"""BFS ile tum upstream functions bul."""':
        '"""Find all upstream functions via BFS."""',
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
