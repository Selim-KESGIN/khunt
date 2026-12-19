"""SARIF 2.1.0 disari — full-scan raporunu standart forma cevirir.

GitHub Code Scanning, CI kapilari ve IDE entegrasyonlari icin.
Kaynak deseni: loomscan --sarif (23-10-2026 karsilastirma).

Desteklenen analizorleri:
    bug_scanner, owasp_scanner  -> sonuc.bugs / sonuc.ornekler
        {rule, severity, location: "dosya:satir", message, fix?, cwe?}
    standards_checker           -> sonuc.ornekler
        {rule, file, line, msg}
    legal_analyzer              -> sonuc.ornekler
        {rule_id, severity, message, location, suggestion?}

Baska sekiller sessizce atlanir (hata degil — bilinen cekirdek korunur).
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
    """'/a/b.py:85' -> ('/a/b.py', 85); satir yoksa 0."""
    if ":" in loc:
        dosya, _, satir = loc.rpartition(":")
        if satir.isdigit():
            return dosya, int(satir)
    return loc, 0


def _normalize_finding(
    ad: str, f: Dict[str, Any], base_uri: str
) -> Optional[Dict[str, Any]]:
    """Tek bulguyu SARIF result sekillerine normalize et."""
    kural = f.get("rule") or f.get("rule_id") or ""
    mesaj = f.get("message") or f.get("msg") or ""
    severity = str(f.get("severity", "")).lower()

    if "file" in f and f.get("file"):
        dosya, satir = str(f["file"]), int(f.get("line") or 0)
    else:
        loc = str(f.get("location", ""))
        if not loc:
            return None
        dosya, satir = _split_location(loc)

    if not kural or not mesaj:
        return None

    # Proje kokundeki (dosya seviyesi olmayan) bulgularda goreli URI bos kalir;
    # o zaman mutlak URI kullanilir ve uriBaseId verilmez (SARIF: uri bos olamaz).
    artifact: Dict[str, Any] = {"uri": dosya}
    if base_uri and dosya.startswith(base_uri):
        goreli = dosya[len(base_uri) :].lstrip("/")
        if goreli:
            artifact = {"uri": goreli, "uriBaseId": "ROOT"}

    result: Dict[str, Any] = {
        "ruleId": f"kscan.{kural}",
        "level": _SEVERITY_MAP.get(severity, "warning"),
        "message": {"text": f"[{ad}] {mesaj}"},
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": artifact,
                    "region": {"startLine": max(satir, 1)},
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


def _extract_findings(rapor: Dict[str, Any], base_uri: str) -> List[Dict[str, Any]]:
    """Raporun analizorlerinden bulgu listesi cikar."""
    results: List[Dict[str, Any]] = []
    analizorler = rapor.get("analizorler", {})
    if not isinstance(analizorler, dict):
        return results

    for ad, kayit in analizorler.items():
        if not isinstance(kayit, dict) or kayit.get("durum") != "calisti":
            continue
        sonuc = kayit.get("sonuc")
        if not isinstance(sonuc, dict):
            continue
        havuz: List[Dict[str, Any]] = []
        for anahtar in ("bugs", "ornekler", "findings", "bulgular"):
            deger = sonuc.get(anahtar)
            if isinstance(deger, list):
                havuz = [x for x in deger if isinstance(x, dict)]
                if havuz:
                    break
        for f in havuz:
            r = _normalize_finding(ad, f, base_uri)
            if r:
                results.append(r)
    return results


def build_sarif(rapor: Dict[str, Any]) -> Dict[str, Any]:
    """Full-scan raporundan SARIF 2.1.0 dokumani uretir."""
    proje = str(rapor.get("proje", ""))
    results = _extract_findings(rapor, proje)

    kural_kitapligi: Dict[str, Dict[str, Any]] = {}
    for r in results:
        rid = r["ruleId"]
        if rid not in kural_kitapligi:
            kural_kitapligi[rid] = {
                "id": rid,
                "name": rid.split(".", 1)[1] if "." in rid else rid,
                "shortDescription": {"text": f"kscan kurali: {rid}"},
                "defaultConfiguration": {"level": "warning"},
            }
    rules = list(kural_kitapligi.values())

    for r in results:
        r["ruleIndex"] = rules.index(kural_kitapligi[r["ruleId"]])

    run: Dict[str, Any] = {
        "tool": {
            "driver": {"name": TOOL_NAME, "version": TOOL_VERSION, "rules": rules}
        },
        "results": results,
    }
    if proje:
        # Goreli URI kullanan bulgular uriBaseId=ROOT ile cozulur;
        # proje kokundeki bulgular zaten mutlak URI tasiyormus (loop gerekmez).
        run["originalUriBaseIds"] = {
            "ROOT": {
                "uri": proje.replace("\\", "/") + "/",
                "description": "Tarama hedefi proje kok dizini",
            }
        }

    return {
        "version": SARIF_VERSION,
        "$schema": SARIF_SCHEMA,
        "runs": [run],
    }
