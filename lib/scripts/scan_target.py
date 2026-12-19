#!/usr/bin/env python3
"""Dis dosya fullscan — Code-RAG Pro analizorleriyle hedef dosyayi tara.

Kullanim:
    python3 scan_target.py <hedef_dosya.py>
    python3 scan_target.py <hedef_dosya.py> --json

Analizorler (tumu hedef dosya uzerinde):
    - BugScanner        (31 _check_*; 26 RULES aktif, 21 CWE)
    - AIStandardsChecker (14 CODING kurali)
    - CodeReviewer      (10 _check_*)
    - OWASPScanner      (OWASP Top 10; BugScanner ciktilari uzerinde)

Cikti: analizor bazinda bulgu + toplam (CWE bug vs kod-stili ayrimi).
Calisan analizorun import hatasi digerlerini etkilemez (her biri try/except).
"""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path
from typing import Any

CODE_RAG = "/home/gm/_test_only"

# Code-RAG Pro modulleri (bug_scanner, standards_checker, reviewer, owasp_scanner) bu dizinde
sys.path.insert(0, CODE_RAG)


def _chunks_of(target: Path) -> list[dict[str, Any]]:
    """Hedef dosyadan AST ile fonksiyon/sinif chunk'lari cikar (BugScanner icin)."""
    src = target.read_text()
    lines = src.splitlines()
    tree = ast.parse(src)
    chunks: list[dict[str, Any]] = []
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            chunks.append(
                {
                    "text": "\n".join(lines[n.lineno - 1 : n.end_lineno]),
                    "file": target.name,
                    "function_name": n.name,
                    "start_line": n.lineno,
                }
            )
    return chunks


def _run_bugscanner(target: Path) -> dict[str, Any]:
    from bug_scanner import BugScanner

    bs = BugScanner()
    bs._chunks = _chunks_of(target)
    bs._loaded = True
    bugs = bs.scan()
    return {"bulgu": len(bugs), "detay": bugs[:10]}


def _run_standards(target: Path) -> dict[str, Any]:
    from standards_checker import AIStandardsChecker

    src = target.read_text()
    try:
        checker = AIStandardsChecker()
    except TypeError:
        checker = AIStandardsChecker({})
    violations = checker.check_file(target, src)
    return {"bulgu": len(violations), "detay": [str(v)[:140] for v in violations[:10]]}


def _run_reviewer(target: Path) -> dict[str, Any]:
    from reviewer import CodeReviewer

    cr = CodeReviewer()
    rev = cr.review_file(str(target))
    issues = rev.get("issues") or rev.get("violations") or rev.get("problems") or []
    return {"bulgu": len(issues), "detay": issues[:6], "keys": list(rev.keys())[:8]}


def _run_owasp(bugs: list[dict[str, Any]]) -> dict[str, Any]:
    from owasp_scanner import OWASPScanner

    ow = OWASPScanner()
    found = ow.scan(bugs)
    return {"bulgu": len(found), "detay": found[:6]}


def run(target: Path) -> dict[str, Any]:
    """Tum analizorleri hedef dosya uzerinde calistir; sonuc dict dondurur."""
    results: dict[str, dict[str, Any]] = {}
    for name, fn in (
        ("BugScanner", lambda: _run_bugscanner(target)),
        ("AIStandardsChecker", lambda: _run_standards(target)),
        ("CodeReviewer", lambda: _run_reviewer(target)),
    ):
        try:
            results[name] = fn()  # type: ignore[no-untyped-call]
        except Exception as e:  # noqa: BLE001 - analizor hatasi digerlerini durdurmasin
            results[name] = {"hata": f"{type(e).__name__}: {e}"}
    # OWASP: BugScanner ciktilari uzerinde (post-processor)
    bs_bugs = (results.get("BugScanner") or {}).get("detay", []) or []
    try:
        results["OWASPScanner"] = _run_owasp(bs_bugs)
    except Exception as e:  # noqa: BLE001
        results["OWASPScanner"] = {"hata": f"{type(e).__name__}: {e}"}
    return results


def _report(target: Path, results: dict[str, Any]) -> None:
    print(f"=== FULLSCAN: {target} ===")
    total_bugs = 0
    for name, r in results.items():
        if "hata" in r:
            print(f"  [HATA] {name}: {r['hata']}")
            continue
        n = r.get("bulgu", 0)
        total_bugs += n
        print(f"  {name:20} bulgu: {n}")
        for d in r.get("detay", [])[:5]:
            s = (
                d
                if isinstance(d, str)
                else json.dumps(d, ensure_ascii=False, default=str)
            )
            print(f"        - {s[:120]}")
    print(f"=== TOPLAM: {total_bugs} bulgu (CWE + kod-stili birlestirilmis) ===")


def main() -> int:
    args = [a for a in sys.argv[1:]]
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if not args:
        print("Kullanim: python3 scan_target.py <hedef_dosya.py> [--json]")
        return 2
    target = Path(args[0])
    if not target.exists():
        print(f"HATA: hedef dosya bulunamadi: {target}")
        return 2
    results = run(target)
    if as_json:
        print(
            json.dumps(
                {"hedef": str(target), "sonuc": results},
                ensure_ascii=False,
                indent=2,
                default=str,
            )
        )
    else:
        _report(target, results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
