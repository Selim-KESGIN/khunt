#!/usr/bin/env python3
"""i18n kalite pass 2: karisik-dil satirlari (bm25/bug_scanner/cfg/cli)."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    "metadatas: Her biri 'text' field iceren metadata listesi.":
        "metadatas: metadata list where each entry has a 'text' field.",
    "Kod icin ozel tokenizasyon:": "Code-specific tokenization:",
    "Index verilerini iceren dict (json.dump ile kaydedilebilir).":
        "Dict containing index data (serializable with json.dump).",
    "data: to_dict() ile kaydedilmis index verisi.":
        "data: index data saved via to_dict().",
    "Her tespit icin:": "For each finding:",
    "Her tespit CWE (Common Weakness Enumeration) ID'si ile referanslanir.":
        "Each finding is referenced by a CWE (Common Weakness Enumeration) ID.",
    "# NOTE: deep_nesting_critical (CWE-000) kaldirildi — keyfi esik, gercek CWE degil":
        "# NOTE: deep_nesting_critical (CWE-000) removed — arbitrary threshold, not a real CWE",
    "Dosya metadata'da yoksa (index old veya kapsam disi) empty liste doner;":
        "Returns an empty list when the file is not in metadata (stale index or out of scope);",
    "# Tek line string temizle (2 pass nested icin)":
        "# Clean single-line strings (for 2-pass nesting)",
    "# Smart filter: logger.debug/logging call varsa normal except, ihlal degil":
        "# Smart filter: a logger.debug/logging call is a normal except, not a violation",
    '"""SQL injection: f-string veya % formatting ile SQL query."""':
        '"""SQL injection: SQL query built with f-string or % formatting."""',
    '"""Command injection: shell=True veya kullanici input ile subprocess."""':
        '"""Command injection: subprocess with shell=True or user input."""',
    "# String literal'lari temizle (kendi error mesajlarimizi taramamak icin)":
        "# Strip string literals (so we do not scan our own error messages)",
    "daemon icinde her istek/call new interpreter + import + connection maliyeti":
        "Inside the daemon, every request/call costs a new interpreter + import + connection",
    '"Kalici worker subprocess\'i (stdin/stdout) veya pool kullan; her cagrida " "new interpreter baslatma",':
        '"Use a persistent worker subprocess (stdin/stdout) or a pool; do not " "start a new interpreter on every call",',
    "(veya long omurlu call yolunu) bloklar. Non-blocking (asyncio, pool) tercih.":
        "(or the long-lived call path) blocks. Prefer non-blocking (asyncio, pool).",
    '"asyncio.sleep) veya calisma havuzu (thread pool)",':
        '"asyncio.sleep) or a worker pool (thread pool)",',
    "# subprocess — blocking I/O (PERF-001 ile kesisir; here bloklayici olarak).":
        "# subprocess — blocking I/O (overlaps with PERF-001; treated as blocking here).",
    "# Async context'te senkron file I-O (async def icinde open().read()).":
        "# Synchronous file I/O in an async context (open().read() inside async def).",
    "# Singleton pattern: if X is None: X = ...  — bu race condition degil":
        "# Singleton pattern: if X is None: X = ...  — this is not a race condition",
    '"""Tek function icin CFG analysis yap."""':
        '"""Run CFG analysis for a single function."""',
    "# Lazy imports — cikarsal importu onlemek icin":
        "# Lazy imports — to avoid top-level import cost",
    "tanimlanir; register_subparsers() ile kaydedilir.":
        "defined here; registered via register_subparsers().",
    "tanimli olmayabilir -> getattr ile back donuslu varsayilanlar.":
        "may not be defined in that namespace -> fallback defaults via getattr.",
    'fmt.print_error(f"Diff modu: proje a git deposu degil: {args.path}")':
        'fmt.print_error(f"diff mode: project is not a git repository: {args.path}")',
    "# SARIF bellek ici (baseline karsilastirmasi icin de lazim)":
        "# SARIF in memory (also needed for baseline comparison)",
    "# report dosyasina back yaz (baseline bolumu ile)":
        "# write back to the report file (with the baseline section)",
    "# `target` function ADIDIR, path degil; yanlis in use sessiz 0 yerine":
        "# `target` is a function NAME, not a path; instead of a silent 0 on misuse",
    'fmt.print_error("Target function name olmali, path degil; tum proje icin: kscan bugs")':
        'fmt.print_error("target must be a function name, not a path; for the whole project: kscan bugs")',
    'fmt.print_error("Kod belirtilmedi (--file veya --code).")':
        'fmt.print_error("no code given (--file or --code).")',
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
