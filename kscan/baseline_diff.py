"""Baseline (referans) modu — onceki taramayla karsilastirir.

Kullanici deneyimi (loomscan --baseline deseni, detekt ilhamli):
    1) Run a scan once and store the reference with `--save-baseline`
    2) In later scans, ask "what is new?" with `--baseline`

Karsilastirma key: (ruleId, uri, line) — line kayarlari new finding
olarak gorunur (v1; beklenen, dokumante).

Input/icip output: SARIF 2.1.0 (build_sarif output) — standart format.

Author: Selim Keskin
"""

from __future__ import annotations

from typing import Any, Dict, List, Set, Tuple


def _keys(results: List[Dict[str, Any]]) -> Set[Tuple[str, str, int]]:
    """SARIF results listesinden (ruleId, uri, line) key kumesi."""
    kum: Set[Tuple[str, str, int]] = set()
    for r in results:
        try:
            loc = r["locations"][0]["physicalLocation"]
            uri = loc["artifactLocation"]["uri"]
            line = loc.get("region", {}).get("startLine", 0)
            kum.add((r["ruleId"], uri, int(line)))
        except (KeyError, IndexError, ValueError, TypeError):
            continue
    return kum


def _kisa(r: Dict[str, Any]) -> Dict[str, Any]:
    """Short finding display for the report."""
    try:
        loc = r["locations"][0]["physicalLocation"]
        return {
            "rule": r["ruleId"],
            "file": loc["artifactLocation"]["uri"],
            "line": loc.get("region", {}).get("startLine", 0),
            "mesaj": r["message"]["text"][:120],
        }
    except (KeyError, IndexError):
        return {"rule": r.get("ruleId", "?"), "mesaj": "konum cikarilamadi"}


def diff_baselines(old: List[Dict[str, Any]], new: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Iki SARIF results listesini karsilastirir.

    Doner: {new: [...], fixed: [...], unchanged: int, summary: str}
    """
    eski_k = _keys(old)
    yeni_k = _keys(new)

    def key(r: Dict[str, Any]) -> Tuple[str, str, int]:
        loc = r["locations"][0]["physicalLocation"]
        return (
            r["ruleId"],
            loc["artifactLocation"]["uri"],
            loc.get("region", {}).get("startLine", 0),
        )

    yeni_bulgu = [r for r in new if key(r) not in eski_k]
    fixed = [r for r in old if key(r) not in yeni_k]
    same = len(yeni_k & eski_k)

    summary = f"baseline: {len(yeni_bulgu)} new / {len(fixed)} fixed / {same} degisiz"
    return {
        "new": [_kisa(r) for r in yeni_bulgu],
        "fixed": [_kisa(r) for r in fixed],
        "unchanged": same,
        "summary": summary,
    }
