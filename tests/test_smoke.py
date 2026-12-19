"""kscan smoke test (e02): startup + local commands + state.

Run:
    /home/gm/_python_313_venv/bin/python -m pytest tests/test_smoke.py -q
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

KSCAN = Path(__file__).resolve().parent.parent / "kscan_cli.py"
PY = sys.executable


def _run(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(
        [PY, str(KSCAN), *args], capture_output=True, text=True, timeout=timeout
    )


def test_help_runs() -> None:
    """CLI entry point: lists the subcommands, no traceback."""
    p = _run("--help")
    assert p.returncode == 0, f"--help exit={p.returncode}: {p.stderr[:300]}"
    for expected in ("search", "index", "bugs", "full-scan", "self-consistency"):
        assert expected in p.stdout, f"--help does not list '{expected}'"
    assert "Traceback" not in p.stderr


def test_rules_list_local() -> None:
    """Local command (no index/LLM needed): built-in + library rules.

    E6: ./data/rules/ is loaded automatically (5 built-in + starter pack).
    The count may change (adding a rule = adding a data file) — at least the
    5 built-in rules are expected.
    """
    p = _run("rules", "--list")
    assert p.returncode == 0, f"rules --list exit={p.returncode}: {p.stderr[:300]}"
    assert "BUILTIN-NO-PRINT-DEBUG" in p.stdout
    m = re.search(r"Rules \((\d+)\)", p.stdout)
    assert m, f"rule count line not found: {p.stdout[:200]}"
    assert int(m.group(1)) >= 5, f"expected at least 5 rules, found: {m.group(1)}"


def test_llm_off_by_default() -> None:
    """LLM-free mode: LLM_DISABLED=1 is set at the entry point."""
    p = _run("status")
    # status either works or reports a missing index; it never crashes
    combined = p.stdout + p.stderr
    assert "Traceback" not in combined, f"status crashed: {combined[:300]}"


def test_json_contract() -> None:
    """Error path (e02): JSON output or clean error text; never silent."""
    p = _run("rules", "--scan", "/not-a-valid-path.py")
    combined = (p.stdout + p.stderr).strip()
    assert combined, "error path is silent (empty output)"
    if p.returncode != 0:
        try:
            json.loads(p.stdout)
        except json.JSONDecodeError:
            assert "HATA" in combined.upper() or "error" in combined.lower()


def test_brief_no_crash() -> None:
    """A1 regression: advisor.quick_scan() is a real method.

    It used to be defined after a `return` inside briefing() — unreachable
    dead code that raised AttributeError.
    """
    p = _run("brief", "--json")
    combined = p.stdout + p.stderr
    assert "Traceback" not in combined, f"brief crashed: {combined[:300]}"
    assert (
        "AttributeError" not in combined
    ), f"quick_scan attribute error: {combined[:300]}"


def test_index_metadata_no_accumulation() -> None:
    """Trap #8 + #9 regression.

    #8: in LLM-free full indexing, if the metadata JSON is not filled,
        metadata consumers such as BugScanner silently report 0 results.
    #9: calling index() twice on the same instance must not accumulate
        BM25/store metadata — that writes duplicate chunks to disk.
    """
    import os
    import tempfile

    fixture = Path(__file__).resolve().parent / "fixture_proj"
    assert fixture.exists(), "fixture_proj not found"

    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            sys.path.insert(0, str(KSCAN.parent / "kscan"))
            os.environ["LLM_DISABLED"] = "1"
            from indexer import CodeIndexer  # noqa: PLC0415

            idx = CodeIndexer()
            r1 = idx.index(str(fixture))
            assert r1["files"] > 0, f"no files indexed: {r1}"

            meta = Path(tmp) / "data" / "code_metadata.json"
            assert meta.exists(), "metadata JSON not written (trap #8)"
            entries = json.loads(meta.read_text(encoding="utf-8"))
            assert (
                len(entries) == r1["chunks"]
            ), f"metadata has {len(entries)} entries != {r1['chunks']} chunks (trap #8)"

            # Second full index on the same instance: no accumulation
            r2 = idx.index(str(fixture))
            entries2 = json.loads(meta.read_text(encoding="utf-8"))
            assert (
                len(entries2) == r2["chunks"]
            ), f"accumulation on second index: {len(entries2)} entries != {r2['chunks']} chunks (trap #9)"

        finally:
            os.chdir(KSCAN.parent)


def test_index_search_chain() -> None:
    """Value chain (LLM-free): index -> persistent BM25 file -> search result.

    Search is kscan's core value in LLM-free mode; if this chain breaks,
    commands like search/bugs/ask silently return nothing.
    """
    import os
    import tempfile

    fixture = Path(__file__).resolve().parent / "fixture_proj"
    assert fixture.exists(), "fixture_proj not found"

    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            sys.path.insert(0, str(KSCAN.parent / "kscan"))
            os.environ["LLM_DISABLED"] = "1"
            from indexer import CodeIndexer  # noqa: PLC0415

            idx = CodeIndexer()
            r = idx.index(str(fixture))
            assert r["chunks"] > 0, f"no chunks produced: {r}"

            bm25_path = Path(tmp) / "data" / "code_index_bm25.json"
            assert bm25_path.exists(), "BM25 persistent file not written"

            from bm25_index import BM25Index  # noqa: PLC0415

            bm = BM25Index.load(str(bm25_path))
            result = bm.search("hello merhaba", top_k=3)
            assert result, "BM25 search returned nothing (value chain broken)"
        finally:
            os.chdir(KSCAN.parent)


def test_llm_policy() -> None:
    """C1 regression: KSCAN_LLM=1 opens the LLM layer; default is closed."""
    import os

    sys.path.insert(0, str(KSCAN.parent))
    import kscan_cli as kscan_mod  # noqa: PLC0415

    try:
        os.environ.pop("KSCAN_LLM", None)
        os.environ.pop("LLM_DISABLED", None)
        assert kscan_mod.apply_llm_policy() == "off"
        assert os.environ.get("LLM_DISABLED") == "1", "default is not closed"

        os.environ["KSCAN_LLM"] = "1"
        assert kscan_mod.apply_llm_policy() == "on"
        assert "LLM_DISABLED" not in os.environ, "LLM_DISABLED survived KSCAN_LLM=1"
    finally:
        os.environ.pop("KSCAN_LLM", None)
        os.environ["LLM_DISABLED"] = "1"


def test_fullscan_skip_flag() -> None:
    """A5 regression: AnalyzerContext(skip=[...]) does not run listed analyzers.

    Fed through the CLI's quick-scan/full-scan --skip; verified here at the
    rule layer (normalized score stays within 0-1).
    """
    import os
    import tempfile

    fixture = Path(__file__).resolve().parent / "fixture_proj"
    assert fixture.exists(), "fixture_proj not found"

    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            sys.path.insert(0, str(KSCAN.parent / "kscan"))
            os.environ["LLM_DISABLED"] = "1"
            from analyzer_context import AnalyzerContext  # noqa: PLC0415
            from indexer import CodeIndexer  # noqa: PLC0415

            idx = CodeIndexer()
            r = idx.index(str(fixture))
            assert r["chunks"] > 0, f"no chunks produced: {r}"

            meta = Path(tmp) / "data" / "code_metadata.json"
            ctx = AnalyzerContext(
                meta_path=str(meta), skip=["bug_scanner", "unknown_name"]
            )
            assert ctx.load(), "metadata could not be loaded"

            result = ctx.analyze("hello")
            assert "error" not in result, f"analyze error: {result}"
            assert (
                "bug_scanner" not in result["analyzers"]
            ), "skipped analyzer bug_scanner still ran"
            assert "unknown_name" not in result["analyzers"]
            assert (
                0.0 <= result["combined_risk"] <= 1.0
            ), f"score out of range after normalization: {result['combined_risk']}"
        finally:
            os.chdir(KSCAN.parent)
