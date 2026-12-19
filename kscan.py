#!/usr/bin/env python3
"""kscan — Code-RAG Pro'nun LLM'siz tool evi.

Cekirdek: index + BM25 + 56 analiz komutu (bugs, owasp, dataflow, cfg,
clones, impact, xref, graph, report, ...).

LLM politikasi (C1): KSCAN_LLM=1 ile LLM katmani acilir (:8080);
varsayilan KAPALI (LLM_DISABLED=1) — semantik katman = asistan.

Kullanim:
    kscan <komut> [args]           (PATH: ~/.local/bin/kscan)
    python kscan.py <komut>        (direkt)
    KSCAN_LLM=1 kscan <komut>      (LLM-bagimli analizorler)

Kaynak: _test_only (code-rag-pro v9.1.0) -> lib/ (kuratli kopya).
Veri:   tools/kscan/data/ (goreli ./data/ varsayilanlari buraya cozulur).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent


def apply_llm_policy() -> str:
    """C1: LLM politikasi.

    KSCAN_LLM=1 -> LLM katmani acik (:8080); aksi halde kapali (varsayilan,
    LLM_DISABLED=1). Donen deger: "acik" | "kapali".
    """
    if os.environ.get("KSCAN_LLM") == "1":
        os.environ.pop("LLM_DISABLED", None)
        return "acik"
    os.environ.setdefault("LLM_DISABLED", "1")
    return "kapali"


def main() -> int:
    """Giris: LLM politikasi (C1) + lib sys.path + CLI calistir."""
    apply_llm_policy()
    os.chdir(KOK)  # goreli ./data/ yollari tools/kscan/data/ olsun
    sys.path.insert(0, str(KOK / "lib"))
    from cli import main as _cli_main

    return _cli_main()


if __name__ == "__main__":
    raise SystemExit(main())
