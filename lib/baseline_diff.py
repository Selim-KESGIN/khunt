"""Baseline (referans) modu — onceki taramayla karsilastirir.

Kullanici deneyimi (loomscan --baseline deseni, detekt ilhamli):
    1) Bir kere tarama yapip `--save-baseline` ile referans kaydet
    2) Sonraki taramalarda `--baseline` ile "yeni neler cikti?" sorusunu sor

Karsilastirma anahtari: (ruleId, uri, satir) — satir kayarlari yeni bulgu
olarak gorunur (v1; beklenen, dokumante).

Girdi/icip cikti: SARIF 2.1.0 (build_sarif ciktisi) — standart format.
"""

from __future__ import annotations

from typing import Any, Dict, List, Set, Tuple


def _keys(results: List[Dict[str, Any]]) -> Set[Tuple[str, str, int]]:
    """SARIF results listesinden (ruleId, uri, satir) anahtar kumesi."""
    kum: Set[Tuple[str, str, int]] = set()
    for r in results:
        try:
            loc = r["locations"][0]["physicalLocation"]
            uri = loc["artifactLocation"]["uri"]
            satir = loc.get("region", {}).get("startLine", 0)
            kum.add((r["ruleId"], uri, int(satir)))
        except (KeyError, IndexError, ValueError, TypeError):
            continue
    return kum


def _kisa(r: Dict[str, Any]) -> Dict[str, Any]:
    """Rapor icin kisa bulgu gorunumu."""
    try:
        loc = r["locations"][0]["physicalLocation"]
        return {
            "rule": r["ruleId"],
            "dosya": loc["artifactLocation"]["uri"],
            "satir": loc.get("region", {}).get("startLine", 0),
            "mesaj": r["message"]["text"][:120],
        }
    except (KeyError, IndexError):
        return {"rule": r.get("ruleId", "?"), "mesaj": "konum cikarilamadi"}


def diff_baselines(
    eski: List[Dict[str, Any]], yeni: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """Iki SARIF results listesini karsilastirir.

    Doner: {yeni: [...], duzeltildi: [...], degisim_yok: int, ozet: str}
    """
    eski_k = _keys(eski)
    yeni_k = _keys(yeni)

    def anahtar(r: Dict[str, Any]) -> Tuple[str, str, int]:
        loc = r["locations"][0]["physicalLocation"]
        return (
            r["ruleId"],
            loc["artifactLocation"]["uri"],
            loc.get("region", {}).get("startLine", 0),
        )

    yeni_bulgu = [r for r in yeni if anahtar(r) not in eski_k]
    duzeltildi = [r for r in eski if anahtar(r) not in yeni_k]
    ayni = len(yeni_k & eski_k)

    ozet = f"baseline: {len(yeni_bulgu)} yeni / {len(duzeltildi)} duzeltildi / {ayni} degisiz"
    return {
        "yeni": [_kisa(r) for r in yeni_bulgu],
        "duzeltildi": [_kisa(r) for r in duzeltildi],
        "degisim_yok": ayni,
        "ozet": ozet,
    }
