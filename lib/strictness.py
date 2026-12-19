"""Strictness kademeleri (1-9) — bulgu gvenirligi/onerisi esig.

Desen: loomscan --strictness (PHPStan ilhamli, 23-10-2026 karsilastirma).

Her bulgu bir 1-9 guven seviyesi alir; --strictness N ile yalniz >=N
seviyedeki bulgular SARIF disarina girer. Varsayilan 1 = her sey (eski
davranis korunur).

Seviye haritasi (saydam ve deterministik):
    9  error + yuksek risk (CVSS>=9 veya CWE etiketli)
    8  error (diger)
    7  warning + yuksek risk kurali (injection/leak ailesi)
    5  warning (diger)
    3  info
    1  none / belirsiz
"""

from __future__ import annotations

from typing import Any, Dict, List

# Injection/leak ailesi: warning olsa bile guven seviyesi 7
_YUKSEK_RISK_KURALLAR = {
    "sql_injection",
    "command_injection",
    "path_traversal",
    "xss",
    "ssrf",
    "deserialization",
    "connection_leak",
    "resource_leak",
    "hardcoded_secret",
    "weak_cipher",
    "insecure_random",
}


def confidence_level(finding: Dict[str, Any]) -> int:
    """Tek bulgudan 1-9 guven seviyesi hesapla."""
    kural = str(finding.get("rule") or finding.get("rule_id") or "").lower()
    severity = str(finding.get("severity", "")).lower()
    cwe = str(finding.get("cwe", ""))
    cvss = finding.get("cvss") or finding.get("max_cvss") or 0.0

    try:
        cvss = float(cvss)
    except (TypeError, ValueError):
        cvss = 0.0

    yuksek_risk = cwe.startswith("CWE") or cvss >= 9.0 or kural in _YUKSEK_RISK_KURALLAR

    if severity in ("error", "critical"):
        return 9 if yuksek_risk else 8
    if severity in ("warning", "warn"):
        return 7 if yuksek_risk else 5
    if severity in ("info", "low"):
        return 3
    return 1


def filter_by_strictness(
    results: List[Dict[str, Any]], level: int
) -> List[Dict[str, Any]]:
    """SARIF results listesini guven esigine gore filtrele.

    properties.confidence eksikse bulgu korunur (eski raporlara uyum).
    """
    if level <= 1:
        return results
    out = []
    for r in results:
        conf = (r.get("properties") or {}).get("confidence", 9)
        if conf >= level:
            out.append(r)
    return out
