#!/usr/bin/env python3
"""khunt — the LLM-free tool home of Code-RAG Pro.

Core: index + BM25 + 56 analysis commands (bugs, owasp, dataflow, cfg,
clones, impact, xref, graph, report, ...).

LLM policy (C1): the LLM layer is enabled with KHUNT_LLM=1 (:8080);
it is OFF by default (LLM_DISABLED=1) — the semantic layer is the assistant.

Usage:
    khunt <command> [args]         (PATH: ~/.local/bin/khunt)
    python khunt_cli.py <command>  (direct)
    KHUNT_LLM=1 khunt <command>    (LLM-dependent analyzers)

Source: _test_only (code-rag-pro v9.1.0) -> khunt/ (curated copy).
Data:   /home/gm/_khunt/data/ (relative ./data/ defaults resolve here).

Author: Selim Keskin
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent


def apply_llm_policy() -> str:
    """C1: LLM policy.

    KHUNT_LLM=1 -> the LLM layer is open (:8080); otherwise closed (default,
    LLM_DISABLED=1). Returns "on" | "off".
    """
    if os.environ.get("KHUNT_LLM") == "1":
        os.environ.pop("LLM_DISABLED", None)
        return "on"
    os.environ.setdefault("LLM_DISABLED", "1")
    return "off"


def main() -> int:
    """Entry: LLM policy (C1) + lib sys.path + run the CLI."""
    apply_llm_policy()
    os.chdir(KOK)  # keep relative ./data/ paths inside the tool home
    sys.path.insert(0, str(KOK / "khunt"))
    from cli import main as _cli_main

    return _cli_main()


if __name__ == "__main__":
    raise SystemExit(main())
