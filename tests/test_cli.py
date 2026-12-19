"""CLI catalog tests: every command's --help works, --version and exit codes.

    /home/gm/_python_313_venv/bin/python -m pytest tests/test_cli.py -q

Purpose: automatically verify that all 62 commands import/parse without
crashing and that machine-facing exit codes hold for CI use.
"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

KOK = Path(__file__).resolve().parent.parent
PY = sys.executable
KHUNT = [PY, str(KOK / "khunt_cli.py")]


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [*KHUNT, *args], capture_output=True, text=True, timeout=120, cwd=KOK
    )


def _commands() -> list[str]:
    result = _run("--help")
    block = re.search(r"\{([a-z][a-z0-9-]*(?:,[a-z0-9-]+)+)\}", result.stdout)
    assert block, "--help did not produce a command list"
    return block.group(1).split(",")


def test_command_catalog_is_rich():
    """The catalog must list at least 60 commands (no accidental shrink)."""
    assert len(_commands()) >= 60


@pytest.mark.parametrize("command", _commands())
def test_every_command_help_is_clean(command: str):
    result = _run(command, "--help")
    assert result.returncode == 0, f"{command} --help: {result.stderr[:200]}"


def test_version_flag():
    result = _run("--version")
    assert result.returncode == 0
    assert "khunt" in result.stdout


def test_bugs_rejects_path_argument():
    """`bugs` target is a function name, not a path; CI must see exit 2."""
    result = _run("bugs", "/not/a/valid/path")
    assert result.returncode == 2


def test_full_scan_missing_path_exits_2():
    result = _run("full-scan", "/not/a/valid/path")
    assert result.returncode == 2
