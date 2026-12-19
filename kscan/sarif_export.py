"""SARIF 2.1.0 export — converts the full-scan report to the standard format.

For GitHub Code Scanning, CI gates and IDE integrations.
Source deseni: loomscan --sarif (23-10-2026 karsilastirma).

Desteklenen analizorleri:
    bug_scanner, owasp_scanner  -> sonuc.bugs / sonuc.ornekler
        {rule, severity, location: "file:line", message, fix?, cwe?}
    standards_checker           -> sonuc.ornekler
        {rule, file, line, msg}
    legal_analyzer              -> sonuc.ornekler
        {rule_id, severity, message, location, suggestion?}

Other shapes are silently skipped (not an error — the known core is preserved).

Author: Selim Keskin
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from strictness import confidence_level

SARIF_VERSION = "2.1.0"
SARIF_SCHEMA = "https://json.schemastore.org/sarif-2.1.0.json"
TOOL_NAME = "kscan"
TOOL_VERSION = "9.2.0"

_SEVERITY_MAP = {
    "error": "error",
    "critical": "error",
    "warning": "warning",
    "warn": "warning",
    "medium": "warning",
    "info": "note",
    "low": "note",
    "none": "none",
}


def _split_location(loc: str) -> Tuple[str, int]:
    """'/a/b.py:85' -> ('/a/b.py', 85); 0 when no line."""
    if ":" in loc:
        file, _, line = loc.rpartition(":")
        if line.isdigit():
            return file, int(line)
    return loc, 0


def _normalize_finding(ad: str, f: Dict[str, Any], base_uri: str) -> Optional[Dict[str, Any]]:
    """Normalize a single finding into SARIF result shapes."""
    rule = f.get("rule") or f.get("rule_id") or ""
    mesaj = f.get("message") or f.get("msg") or ""
    severity = str(f.get("severity", "")).lower()

    if "file" in f and f.get("file"):
        file, line = str(f["file"]), int(f.get("line") or 0)
    else:
        loc = str(f.get("location", ""))
        if not loc:
            return None
        file, line = _split_location(loc)

    if not rule or not mesaj:
        return None

    # For findings at the project root (not file-level) the relative URI stays empty;
    # o zaman absolute URI kullanilir ve uriBaseId verilmez (SARIF: uri empty olamaz).
    artifact: Dict[str, Any] = {"uri": file}
    if base_uri and file.startswith(base_uri):
        relative = file[len(base_uri) :].lstrip("/")
        if relative:
            artifact = {"uri": relative, "uriBaseId": "ROOT"}

    result: Dict[str, Any] = {
        "ruleId": f"kscan.{rule}",
        "level": _SEVERITY_MAP.get(severity, "warning"),
        "message": {"text": f"[{ad}] {mesaj}"},
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": artifact,
                    "region": {"startLine": max(line, 1)},
                }
            }
        ],
        "properties": {"confidence": confidence_level(f), "analyzer": ad},
    }
    fix = f.get("fix") or f.get("suggestion")
    if fix:
        result["fixes"] = [{"description": {"text": str(fix)}}]
    cwe = f.get("cwe")
    if cwe:
        result["properties"]["cwe"] = str(cwe)
    return result


def _extract_findings(report: Dict[str, Any], base_uri: str) -> List[Dict[str, Any]]:
    """Report analizorlerinden finding listesi cikar."""
    results: List[Dict[str, Any]] = []
    analizorler = report.get("analizorler", {})
    if not isinstance(analizorler, dict):
        return results

    for ad, kayit in analizorler.items():
        if not isinstance(kayit, dict) or kayit.get("state") != "calisti":
            continue
        sonuc = kayit.get("sonuc")
        if not isinstance(sonuc, dict):
            continue
        havuz: List[Dict[str, Any]] = []
        for key in ("bugs", "ornekler", "findings", "findings"):
            value = sonuc.get(key)
            if isinstance(value, list):
                havuz = [x for x in value if isinstance(x, dict)]
                if havuz:
                    break
        for f in havuz:
            r = _normalize_finding(ad, f, base_uri)
            if r:
                results.append(r)
    return results


def build_sarif(report: Dict[str, Any]) -> Dict[str, Any]:
    """Full-scan report SARIF 2.1.0 dokumani uretir."""
    proje = str(report.get("proje", ""))
    results = _extract_findings(report, proje)

    kural_kitapligi: Dict[str, Dict[str, Any]] = {}
    for r in results:
        rid = r["ruleId"]
        if rid not in kural_kitapligi:
            kural_kitapligi[rid] = {
                "id": rid,
                "name": rid.split(".", 1)[1] if "." in rid else rid,
                "shortDescription": {"text": f"kscan rule: {rid}"},
                "defaultConfiguration": {"level": "warning"},
            }
    rules = list(kural_kitapligi.values())

    for r in results:
        r["ruleIndex"] = rules.index(kural_kitapligi[r["ruleId"]])

    run: Dict[str, Any] = {
        "tool": {"driver": {"name": TOOL_NAME, "version": TOOL_VERSION, "rules": rules}},
        "results": results,
    }
    if proje:
        # Findings use relative URIs resolved with uriBaseId=ROOT;
        # proje kokundeki findings zaten absolute URI tasiyormus (loop gerekmez).
        run["originalUriBaseIds"] = {
            "ROOT": {
                "uri": proje.replace("\\", "/") + "/",
                "description": "Scan target proje kok dizini",
            }
        }

    return {
        "version": SARIF_VERSION,
        "$schema": SARIF_SCHEMA,
        "runs": [run],
    }
