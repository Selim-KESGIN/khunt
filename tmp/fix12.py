#!/usr/bin/env python3
"""i18n pass 12: bekci genisledikten sonra ortaya cikan 148 satirin ilk 40'i."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    "Tum analysis modullerini combines, aksiyon alinabilir report uretir.":
        "Combines all analysis modules and produces an actionable report.",
    '"""Tum analysis modullerinden veri topla."""':
        '"""Collect data from all analysis modules."""',
    "3. Action Plan — onceliklendirilmis, somut duzeltme adimlari":
        "3. Action Plan — prioritized, concrete fix steps",
    "16 analizorun JSON ciktisini alir, LLM'e yorumlatir.":
        "Takes the JSON output of 16 analyzers and has the LLM interpret it.",
    '"""LLM yanitindan JSON cikar (many asamali fallback)."""':
        '"""Extract JSON from the LLM response (multi-stage fallback)."""',
    "# Basit kurallarla summary uret": "# Produce a summary with simple rules",
    "parallel=True (varsayilan): her cekirdege 1 function task; bosalan":
        "parallel=True (default): one function task per core; freed",
    "- Redis varsa Redis, yoksa in-memory blacklist kullanilir":
        "- Uses Redis when present, otherwise an in-memory blacklist",
    "Public endpoint'leri skips, digerlerinde API key kontrolu yapar":
        "Skips public endpoints, checks the API key on the rest",
    '"""Redis connection al. Connection yoksa None dondurur."""':
        '"""Get a Redis connection. Returns None when there is no connection."""',
    "- Layered: presentation → business → data (import zincirinden)":
        "- Layered: presentation → business → data (from the import chain)",
    "Vector aramasini (FAISS) keyword aramasiyla birlestirerek":
        "Combines vector search (FAISS) with keyword search",
    "4. Final: RRF siralamasina gore top-k": "4. Final: top-k by RRF ranking",
    '"""BM25 skoruna gore en iyi k dokumani dondur.':
        '"""Return the best k documents by BM25 score.',
    '"""BM25 skorunu hesapla."""': '"""Compute the BM25 score."""',
    "- Shadowing: builtin isimlerini golgeleme (list, dict, id, type)":
        "- Shadowing: shadowing built-in names (list, dict, id, type)",
    '"""Gecmis bug taramalarini takip eder, trend analysis yapar."""':
        '"""Tracks past bug scans and performs trend analysis."""',
    "Komutlar `cli.commands` alt paketinde modullere ayrilmistir.":
        "Commands are split into modules under the `cli.commands` subpackage.",
    "Tum komutlar from here loads. Her komut grubu kendi modulinde":
        "All commands are loaded from here. Each command group lives in its own module",
    "`--fast` verilirse old 5 cross-risk analizor calisir.":
        "When `--fast` is given, only the 5 legacy cross-risk analyzers run.",
    "Git deponu degilse error doner (None); degisiklik yoksa empty liste.":
        "Returns an error (None) when not a git repo; an empty list when there are no changes.",
    'fmt.console.print("\\n[bold]🔗 Feature Bagimliliklari[/bold]")':
        'fmt.console.print("\\n[bold]🔗 Feature dependencies[/bold]")',
    'if "askiyada" in str(e):': 'if "suspended" in str(e):',
    '"Embedder askida: LLM katmani closed (C1 varsayilani). "':
        '"Embedder suspended: the LLM layer is closed (C1 default). "',
    "# Tum analizor raporlarini topla": "# Collect all analyzer reports",
    'engine.load_dir("./data/rules")  # kitaplik yoksa 0 doner (sessiz)':
        'engine.load_dir("./data/rules")  # returns 0 when the library is missing (silent)',
    '"""Bulgulari show (limit\'li) + summary; --json ise JSON dumper."""':
        '"""Show findings (limited) + summary; dumps JSON with --json."""',
    '"""Node\'un parent function/class adini bul."""':
        '"""Find the parent function/class name of a node."""',
    '"""AST\'den Config siniflarinin alanlarini topla."""':
        '"""Collect Config class fields from the AST."""',
    '"""Config sinifindan field isimlerini toplayan AST visitor."""':
        '"""AST visitor that collects field names from the Config class."""',
    '"""Sistem durumunu shows."""': '"""Shows the system status."""',
    'result = f"\\n\'{target}\' benzerleri:\\n"':
        'result = f"\\nsimilar to \'{target}\':\\n"',
    "Tum komutlar `cli/commands/` paketinde modullere ayrilmistir.":
        "All commands are split into modules under the `cli/commands/` package.",
    "Type 2: Same yapi, different var isimleri":
        "Type 2: same structure, different variable names",
    '"""Variable/function isimlerini jenerik hale getir.':
        '"""Normalize variable/function names.',
    '"""Type-2 clone: same yapi, different var isimleri."""':
        '"""Type-2 clone: same structure, different variable names."""',
    "# gercek kodu different olmali (var isimleri different)":
        "# the real code must differ (variable names differ)",
    '"""Dil-farkinda kod parser.': '"""Language-aware code parser.',
    '"""Function icindeki tum cagrilarin isimlerini cikar."""':
        '"""Extract the names of all calls inside a function."""',
    "rule adedi. Bozuk file uzerine gecilir (kayit tutulur, digerleri":
        "number of rules. A broken file is moved past (recorded, the others",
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
