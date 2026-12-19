"""Strictness kademeleri (1-9) — finding gvenirligi/suggestion esig.

Desen: loomscan --strictness (PHPStan ilhamli, 23-10-2026 karsilastirma).

Each finding gets a confidence level from 1-9; with --strictness N only >=N
seviyedeki findings SARIF disarina girer. Varsayilan 1 = her sey (old
davranis korunur).

Seviye haritasi (saydam ve deterministik):
    9  error + high risk (CVSS>=9 or CWE-tagged)
    8  error (other)
    7  warning + high risk rule (injection/leak family)
    5  warning (other)
    3  info
    1  none / belirsiz

Author: Selim Keskin
"""

from __future__ import annotations

from typing import Any, Dict, List

# Injection/leak family: warning olsa bile guven seviyesi 7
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
    """Compute a confidence level of 1-9 from a single finding."""
    rule = str(finding.get("rule") or finding.get("rule_id") or "").lower()
    severity = str(finding.get("severity", "")).lower()
    cwe = str(finding.get("cwe", ""))
    cvss = finding.get("cvss") or finding.get("max_cvss") or 0.0

    try:
        cvss = float(cvss)
    except (TypeError, ValueError):
        cvss = 0.0

    yuksek_risk = cwe.startswith("CWE") or cvss >= 9.0 or rule in _YUKSEK_RISK_KURALLAR

    if severity in ("error", "critical"):
        return 9 if yuksek_risk else 8
    if severity in ("warning", "warn"):
        return 7 if yuksek_risk else 5
    if severity in ("info", "low"):
        return 3
    return 1


def filter_by_strictness(results: List[Dict[str, Any]], level: int) -> List[Dict[str, Any]]:
    """SARIF results listesini guven esigine gore filtrele.

    When properties.confidence is missing the finding is kept (compat with old reports).
    """
    if level <= 1:
        return results
    out = []
    for r in results:
        conf = (r.get("properties") or {}).get("confidence", 9)
        if conf >= level:
            out.append(r)
    return out
