"""
OWASP Top 10 + CVSS Scanner — Faz 6.
Guvenlik aciklarini OWASP kategorilerine gore siniflandirir,
CVSS v3.1 base score hesaplar.

Kullanim:
    scanner = OWASPScanner()
    findings = scanner.scan(bug_results)
    for f in findings:
        print(f"{f['owasp_category']}: CVSS {f['cvss_score']}")

CVSS v3.1 Base Score = min(Impact + Exploitability, 10)
  where Impact = 6.42 × ISC_base
  and Exploitability = 8.22 × AV × AC × PR × UI
"""

import logging
from dataclasses import dataclass
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


# OWASP Top 10 (2021) → CWE mapping
OWASP_CWE_MAP = {
    "A1-Broken Access Control": {
        "cwe_ids": ["CWE-22", "CWE-285", "CWE-862", "CWE-863", "CWE-639"],
        "description": "Erisim kontrolu eksikligi veya hatali yetkilendirme",
    },
    "A2-Cryptographic Failures": {
        "cwe_ids": ["CWE-327", "CWE-328", "CWE-916", "CWE-311", "CWE-326"],
        "description": "Zayif/eksik sifreleme, hassas veri acigi",
    },
    "A3-Injection": {
        "cwe_ids": [
            "CWE-89",
            "CWE-77",
            "CWE-79",
            "CWE-94",
            "CWE-95",
            "CWE-74",
            "CWE-601",
            "CWE-918",
        ],
        "description": "SQL, OS, LDAP, XPath, NoSQL enjeksiyonu",
    },
    "A4-Insecure Design": {
        "cwe_ids": ["CWE-362", "CWE-833", "CWE-367", "CWE-840"],
        "description": "Guvenli tasarim eksikligi (race condition, deadlock)",
    },
    "A5-Security Misconfiguration": {
        "cwe_ids": ["CWE-16", "CWE-611", "CWE-942", "CWE-1004"],
        "description": "Hatali guvenlik yapilandirmasi (CORS, debug modu)",
    },
    "A6-Vulnerable Components": {
        "cwe_ids": ["CWE-1104", "CWE-937", "CWE-1035"],
        "description": "Bilinen zafiyetli kutuphane/bilesen kullanimi",
    },
    "A7-Auth Failures": {
        "cwe_ids": ["CWE-287", "CWE-384", "CWE-798", "CWE-307", "CWE-613"],
        "description": "Kimlik dogrulama ve oturum yonetimi hatalari",
    },
    "A8-Software Integrity": {
        "cwe_ids": ["CWE-502", "CWE-494", "CWE-829"],
        "description": "Deserialization, guvenilmeyen kaynaktan kod calistirma",
    },
    "A9-Logging Failures": {
        "cwe_ids": ["CWE-117", "CWE-223", "CWE-532", "CWE-778"],
        "description": "Yetersiz loglama ve izleme",
    },
    "A10-SSRF": {
        "cwe_ids": ["CWE-918", "CWE-441"],
        "description": "Server-Side Request Forgery riski",
    },
}


@dataclass
class CVSSVector:
    """CVSS v3.1 vektor bilesenleri."""

    AV: str = "N"  # Attack Vector: N/A/L/P
    AC: str = "L"  # Attack Complexity: L/H
    PR: str = "N"  # Privileges Required: N/L/H
    UI: str = "N"  # User Interaction: N/R
    S: str = "U"  # Scope: U/C
    C: str = "H"  # Confidentiality: H/L/N
    I: str = "H"  # Integrity: H/L/N
    A: str = "H"  # Availability: H/L/N


class CVSSScorer:
    """CVSS v3.1 Base Score hesaplayici."""

    # Weight mappings
    _AV = {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.2}
    _AC = {"L": 0.77, "H": 0.44}
    _PR = {"N": 0.85, "L": 0.62, "H": 0.27}  # Unchanged scope
    _PR_S = {"N": 0.85, "L": 0.68, "H": 0.50}  # Changed scope
    _UI = {"N": 0.85, "R": 0.62}
    _CIA = {"H": 0.56, "L": 0.22, "N": 0.0}

    def score(self, vector: CVSSVector) -> float:
        """CVSS v3.1 Base Score hesapla."""
        # Exploitability
        av = self._AV.get(vector.AV, 0.85)
        ac = self._AC.get(vector.AC, 0.77)
        pr = (
            self._PR.get(vector.PR, 0.85)
            if vector.S == "U"
            else self._PR_S.get(vector.PR, 0.85)
        )
        ui = self._UI.get(vector.UI, 0.85)

        exploitability = 8.22 * av * ac * pr * ui

        # Impact
        c = self._CIA.get(vector.C, 0.0)
        i = self._CIA.get(vector.I, 0.0)
        a = self._CIA.get(vector.A, 0.0)

        isc_base = 1 - ((1 - c) * (1 - i) * (1 - a))

        if vector.S == "U":
            impact = 6.42 * isc_base
        else:
            impact = 7.52 * (isc_base - 0.029) - 3.25 * pow(isc_base - 0.02, 15)

        if impact <= 0:
            return 0.0

        if vector.S == "U":
            base = min(impact + exploitability, 10)
        else:
            base = min(1.08 * (impact + exploitability), 10)

        return round(base, 1)

    def vector_string(self, vector: CVSSVector) -> str:
        """CVSS vektor string'i uret."""
        return (
            f"CVSS:3.1/"
            f"AV:{vector.AV}/AC:{vector.AC}/PR:{vector.PR}/UI:{vector.UI}/"
            f"S:{vector.S}/C:{vector.C}/I:{vector.I}/A:{vector.A}"
        )

    def severity(self, score: float) -> str:
        """CVSS skorundan severity belirle."""
        if score >= 9.0:
            return "CRITICAL"
        elif score >= 7.0:
            return "HIGH"
        elif score >= 4.0:
            return "MEDIUM"
        elif score >= 0.1:
            return "LOW"
        return "NONE"

    def quick_score(
        self,
        av: str = "N",
        ac: str = "L",
        pr: str = "N",
        ui: str = "N",
        s: str = "U",
        c: str = "H",
        i: str = "H",
        a: str = "H",
    ) -> Dict[str, Any]:
        """Hizli CVSS skoru hesapla."""
        vector = CVSSVector(AV=av, AC=ac, PR=pr, UI=ui, S=s, C=c, I=i, A=a)
        score = self.score(vector)
        return {
            "score": score,
            "severity": self.severity(score),
            "vector": self.vector_string(vector),
        }


class OWASPScanner:
    """OWASP Top 10 kategorilerine gore bug siniflandirmasi."""

    def __init__(self) -> None:
        self._cvss = CVSSScorer()

    def classify(self, bug: Dict[str, Any]) -> Dict[str, Any]:
        """Bir bug'i OWASP kategorisine esle ve CVSS skoru ekle."""
        cwe = bug.get("cwe", "")
        severity = bug.get("severity", "info")

        # OWASP kategorisi bul
        owasp_cat = "Unknown"
        for cat, info in OWASP_CWE_MAP.items():
            if cwe in info["cwe_ids"]:
                owasp_cat = cat
                break

        # CVSS skoru
        if severity == "error":
            cvss_result = self._cvss.quick_score(av="N", ac="L", pr="N", ui="N")
        elif severity == "warning":
            cvss_result = self._cvss.quick_score(
                av="N", ac="L", pr="L", ui="N", c="L", i="L", a="N"
            )
        else:
            cvss_result = self._cvss.quick_score(
                av="L", ac="H", pr="H", ui="R", c="L", i="N", a="N"
            )

        return {
            **bug,
            "owasp_category": owasp_cat,
            "cvss_score": cvss_result["score"],
            "cvss_severity": cvss_result["severity"],
            "cvss_vector": cvss_result["vector"],
        }

    def scan(self, bugs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Bug listesini OWASP + CVSS ile zenginlestir."""
        return [self.classify(b) for b in bugs]

    def summary(self, bugs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """OWASP + CVSS ozeti."""
        enriched = self.scan(bugs)

        by_owasp: Dict[str, int] = {}
        by_cvss: Dict[str, int] = {
            "CRITICAL": 0,
            "HIGH": 0,
            "MEDIUM": 0,
            "LOW": 0,
            "NONE": 0,
        }
        total_cvss = 0.0

        for b in enriched:
            cat = b.get("owasp_category", "Unknown")
            by_owasp[cat] = by_owasp.get(cat, 0) + 1
            sev = b.get("cvss_severity", "NONE")
            by_cvss[sev] += 1
            total_cvss += b.get("cvss_score", 0)

        max_cvss = max((b.get("cvss_score", 0) for b in enriched), default=0)

        return {
            "total_findings": len(enriched),
            "by_owasp_category": by_owasp,
            "by_cvss_severity": by_cvss,
            "avg_cvss": round(total_cvss / max(len(enriched), 1), 1),
            "max_cvss": max_cvss,
            "top_findings": sorted(
                enriched, key=lambda x: x.get("cvss_score", 0), reverse=True
            )[:10],
        }
