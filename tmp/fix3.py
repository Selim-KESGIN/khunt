#!/usr/bin/env python3
"""i18n kalite pass 3: CLI cikti mesajlari ve parser yorumlari."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    'fmt.print_error("Bu query icin prompt_id none")':
        'fmt.print_error("no prompt_id for this query")',
    'fmt.print_error("Kod belirtilmedi (--file veya --code).")':
        'fmt.print_error("no code given (--file or --code).")',
    'fmt.print_info(f"🔍 {args.plugin} plugin ile {len(chunks)} chunk analysis ediliyor...")':
        'fmt.print_info(f"🔍 analyzing {len(chunks)} chunks with the {args.plugin} plugin...")',
    '\'Natural language ranking icin: KSCAN_LLM=1 kscan files "question"\'':
        '\'For natural-language ranking: KSCAN_LLM=1 kscan files "question"\'',
    'fmt.print_error("Eslesme bulunamadi (metadata empty veya --min esigi high olabilir).")':
        'fmt.print_error("no matches found (metadata may be empty or the --min threshold too high).")',
    'return f"\'{args.target}\' bulunamadi veya metadata yuklu degil."':
        'return f"\'{args.target}\' not found or metadata not loaded."',
    'fmt.print_error("Index yuklu degil")':
        'fmt.print_error("index not loaded")',
    '"""Kod dizinini creates veya gunceller."""':
        '"""Create or update the code index."""',
    'fmt.print_error("reportlab yuklu degil: pip install reportlab")':
        'fmt.print_error("reportlab is not installed: pip install reportlab")',
    'fmt.print_warning("--apply icin --validate de required. Once dogrulama yapiliyor...")':
        'fmt.print_warning("--apply also requires --validate. Running validation first...")',
    '[cyan]ask <question>[/cyan]           - RAG + LLM ile question sorma':
        '[cyan]ask <question>[/cyan]           - ask questions with RAG + LLM',
    '[cyan]domain scan <plugin>[/cyan]  - Domain plugin ile scan':
        '[cyan]domain scan <plugin>[/cyan]  - scan with a domain plugin',
    "+ --load (file veya dizin). Scan: file VEYA dizin.":
        "+ --load (file or directory). Scan: a file OR a directory.",
    'fmt.console.print(f"  [dim]... +{len(bulgular) - limit} daha (limit {limit})[/dim]")':
        'fmt.console.print(f"  [dim]... +{len(bulgular) - limit} more (limit {limit})[/dim]")',
    'fmt.print_error("uvicorn yuklu degil. pip install uvicorn")':
        'fmt.print_error("uvicorn is not installed. pip install uvicorn")',
    'fmt.print_error("uvicorn yuklu degil: pip install uvicorn")':
        'fmt.print_error("uvicorn is not installed: pip install uvicorn")',
    'fmt.print_error(f"watchdog yuklu degil: {e}")':
        'fmt.print_error(f"watchdog is not installed: {e}")',
    'fmt.print_error("--function veya --file belirtilmelidir.")':
        'fmt.print_error("--function or --file must be given.")',
    'fmt.print_error("--function, --file veya target belirtilmelidir.")':
        'fmt.print_error("--function, --file or target must be given.")',
    "# Type-1 ile cakismasin diye: en little a instance'in":
        "# To avoid overlap with Type-1: the smallest matching instance's",
    "# Type 2'den Type 1 ile cakisanlari temizle":
        "# From Type 2, remove entries that overlap with Type 1",
    "Python files icin gercek AST uses.": "Uses real ASTs for Python files.",
    '"""Python dosyasini AST ile parse et.':
        '"""Parse a Python file with the AST.',
    "# If hic function/cls_name yoksa, sabit boyutlu chunking":
        "# If there are no functions/classes, use fixed-size chunking",
    '"""Regex tabanli chunking (AST olmayan diller veya regex fallback icin)."""':
        '"""Regex-based chunking (for non-AST languages or as a regex fallback)."""',
    '"""Dosyanin SHA-256 hash\'ini hesapla (incremental index icin).':
        '"""Compute the SHA-256 hash of a file (for incremental indexing).',
    '# FAISS index tipi: "Flat" (kesin) veya "IVF" (fast, yaklasik)':
        '# FAISS index type: "Flat" (exact) or "IVF" (fast, approximate)',
    "# IVF icin nlist (cluster sayisi)": "# nlist for IVF (number of clusters)",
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
