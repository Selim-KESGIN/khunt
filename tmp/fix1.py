#!/usr/bin/env python3
"""i18n kalite pass 1: karisik-dil satirlari okundu, dogru Ingilizce yazildi.

Kullanim: /home/gm/_python_venv/bin/python tmp/fix1.py
Mekanizma: birebir satir eslestirmesi (strip); girinti korunur.
"""

from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

DUSCELTME: dict[str, str] = {
    'return "Metadata yuklu degil."': 'return "Metadata not loaded."',
    '"""Fast JSON summary (CI icin)."""': '"""Fast JSON summary (for CI)."""',
    "Ham JSON raporlarini LLM ile yorumlayarak manager summary,":
        "Interprets raw JSON reports with an LLM to produce a manager summary,",
    "1. Executive Summary — manager icin tek sayfa summary + health note":
        "1. Executive Summary — a one-page summary + health note for managers",
    "2. Hidden Killers — low severity'li ama production'da sistemi cokertecek riskler":
        "2. Hidden Killers — low-severity risks that would crash the system in production",
    '"""Ham analizor raporlarini LLM ile yorumlayan akilli katman.':
        '"""Smart layer that interprets raw analyzer reports with an LLM.',
    '"""LLM context window\'a sigmasi icin report summarize."""':
        '"""Summarize a report so it fits the LLM context window."""',
    '"""LLM yoksa veya error verirse rule-tabanli yorum."""':
        '"""Rule-based interpretation when the LLM is absent or errors."""',
    "Her function icin zengin context:": "Rich context for each function:",
    "self.project_path = project_path  # git_intel: repo Target projede searched (CWD degil)":
        "self.project_path = project_path  # git_intel: repo is searched in the TARGET project (not CWD)",
    '"""Tek function icin tum analizorleri run."""':
        '"""Run all analyzers for a single function."""',
    "- generate_jwt_token() ile token uret":
        "- Generate a token with generate_jwt_token()",
    "- JWT_SECRET ortam var ile imzalanir":
        "- Signed with the JWT_SECRET environment variable",
    "# Varsayilan API key — ortam degiskeninden veya sabit":
        "# Default API key — from the environment variable or a constant",
    "# Per-endpoint rate limits (daha hassas kontrol)":
        "# Per-endpoint rate limits (finer control)",
    '"""API key dogrula (endpoint decorator icin)."""':
        '"""Validate an API key (for the endpoint decorator)."""',
    "Token string veya None.": "The token string, or None.",
    "True if token kara listedeyse, False degilde.":
        "True if the token is blacklisted, False otherwise.",
    "# Her katman icin blok": "# A block for each layer",
    "Her function icin:": "For each function:",
    "Dosya icin:": "For a file:",
    '"""Tek function icin Markdown dokuman."""':
        '"""Markdown documentation for a single function."""',
    '"""A dosyanin tum functions icin dokuman."""':
        '"""Documentation for all functions in a file."""',
    "# Public functions (_ ile baslamayanlar)":
        "# Public functions (those not starting with _)",
    "# Her file icin": "# For each file",
    "1) A kere scan yapip `--save-baseline` ile referans save":
        "1) Run a scan once and store the reference with `--save-baseline`",
    '2) Next taramalarda `--baseline` ile "new neler output?" sorusunu sor':
        '2) In later scans, ask "what is new?" with `--baseline`',
    '"""Report icin short bulgu gorunumu."""':
        '"""Short finding display for the report."""',
    "Zaman icinde proje sagligini takip eder, trend analysis yapar.":
        "Tracks project health over time and performs trend analysis.",
    '"""Trend analysis: zaman icinde iyilesme/kotulesme."""':
        '"""Trend analysis: improvement/degradation over time."""',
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
