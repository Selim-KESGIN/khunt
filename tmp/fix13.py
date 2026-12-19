#!/usr/bin/env python3
"""i18n pass 13: kalan 106 satirin ilk 40'i (custom_rule_engine -> legal_analyzer)."""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    '"""Metni tum kurallarla tara (rule basina TUM eslesmeler)."""':
        '"""Scan the text with all rules (ALL matches per rule)."""',
    "Tum analysis modullerini combines:": "Combines all analysis modules:",
    '"""Karmasiklik skorunu siniflandir."""':
        '"""Classify the complexity score."""',
    '"""Rekursif AST yuruyusuyle var tanim ve kullanimlarini topla."""':
        '"""Collect variable definitions and uses via a recursive AST walk."""',
    '"""Assignment hedefini isle."""': '"""Handle an assignment target."""',
    '"""Value\'dan taint ve sanitize durumunu kontrol et."""':
        '"""Check taint and sanitize status from a value."""',
    '"""Assignment degerinden source tipini cikar."""':
        '"""Extract the source type from an assignment value."""',
    "# Uses zaten call analizinde it alindi — here ek kontrol gerekmez.":
        "# Uses were already collected in the call analysis — no extra check here.",
    '"""AST dugumunden var isimlerini cikar."""':
        '"""Extract variable names from an AST node."""',
    '"""Taint akislarini dict olarak dondur."""':
        '"""Return the taint flows as a dict."""',
    "Import zincirleri, call zincirleri, cls_name hiyerarsileri.":
        "Import chains, call chains, class hierarchies.",
    '"""A function cagiranlarin zincirini cikar.':
        '"""Extract the chain of callers for a function.',
    '"""Import agacini Rich Tree formatinda dondur."""':
        '"""Return the import tree in Rich Tree format."""',
    '"""Cagri zincirini Rich Tree formatinda dondur."""':
        '"""Return the call chain in Rich Tree format."""',
    '"""Bu plugin\'in kurallarini dondur."""':
        '"""Return this plugin\'s rules."""',
    '"""GPU bellegini temizle."""': '"""Clear GPU memory."""',
    '"""Embedding modelinden kaynaklanan errors."""':
        '"""Errors originating from the embedding model."""',
    '"""Kullanici girdisinden gelen file yolunu path traversal\'a karsi kontrol et.':
        '"""Check a file path coming from user input against path traversal.',
    "Projeyi feature'lara (auth, api, db vb) bolup her birinin health raporunu cikarir.":
        "Splits the project into features (auth, api, db, etc.) and reports the health of each.",
    "# 4096 kesim p99'u kapsar ve GPU activation bellegini sinirli holds.":
        "# The 4096 truncation covers p99 and keeps GPU activation memory bounded.",
    '"""embed daemon :8091 sagligi — yukluyse health dict\'i, yoksa None."""':
        '"""Health of the embed daemon on :8091 — a health dict when loaded, else None."""',
    "FileNotFoundError: Metadata yoksa.": "FileNotFoundError: when metadata is missing.",
    "- Target bazli analizorler: target, Faz 2'nin en riskli top-N fonksiyonundan":
        "- Target-based analyzers: targets come from Phase 2's top-N riskiest functions",
    '- git_intel: target proje git deposu ise calisir; degilse report "could not run"':
        '- git_intel: runs when the target project is a git repo; otherwise the report says "could not run"',
    "# 10 independent analizor: cekirdek basina 1 task, bosalan cekirdege dinamik assignment":
        "# 10 independent analyzers: 1 task per core, dynamic assignment to freed cores",
    "# owasp, bug_scanner ciktisini tuketir → paralel grup sonrasinda main in process":
        "# owasp consumes bug_scanner output -> runs in the main process after the parallel group",
    "# Varsayilan rule dosyasi (varsa) — yoksa not doner":
        "# Default rule file (when present) — returns a note when missing",
    "yoksa old rule findings cache'ten donerdi.":
        "otherwise stale rule findings would come back from the cache.",
    "Her (ad, metot_adi) cifti ayri running in process kosar; bosalan cekirdege":
        "Each (name, method) pair runs in its own process; freed cores",
    '"""26 resmi analizorun her birinin state (README §4 listesi)."""':
        '"""Status of each of the 26 official analyzers (README section 4 list)."""',
    '"""Function adini dosyalarda ara."""':
        '"""Search for a function name across files."""',
    "4. RRF skoruna gore sirala → top-k": "4. Sort by RRF score → top-k",
    "# RRF skoruna gore sirala": "# Sort by RRF score",
    "Cagri grafi kullanarak degisikligin etki alanini (blast radius) hesaplar.":
        "Computes the blast radius of a change using the call graph.",
    '"""Public fonksiyonlarda docstring kapsamini report."""':
        '"""Report docstring coverage of public functions."""',
    "Not: Tam git entegrasyonu yoksa, her commit'te complexity simule edilir.":
        "Note: without full git integration, complexity is simulated per commit.",
    '"Kanun, yonetmelik, teblig atiflarini tespit eder. "':
        '"Detects citations of laws, regulations and communiqués. "',
    "# KVKK/GDPR key kelimeleri": "# KVKK/GDPR keywords",
    '"""Mevzuat atiflarini tespit et."""': '"""Detect regulatory citations."""',
    '"suggestion": "Kararin guncelligini ve emsal degerini kontrol et",':
        '"suggestion": "check the currency and precedential value of the decision",',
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
