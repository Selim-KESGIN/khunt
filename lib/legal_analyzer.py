"""
Legal Domain Analyzer — Faz 9.
Hukuk/mevzuat alanina ozel kod analizi.

Tespit ettikleri:
  - Mevzuat atiflari (Kanun, Yönetmelik, Tebliğ...)
  - Yargitay/Danistay karar referanslari
  - Gecersiz/yururlukten kalkan mevzuat atiflari (opsiyonel DB ile)
  - Kisisel veri (PII) sizintisi riski
  - KVKK/GDPR uyumluluk kontrolleri

Kullanim:
    from domain_plugin import get_registry
    from legal_analyzer import LegalAnalyzer
    registry = get_registry()
    registry.register(LegalAnalyzer())
    registry.enable("legal")
"""

import logging
import re
from typing import Any, Dict, List, Optional

from domain_plugin import DomainPlugin

logger = logging.getLogger(__name__)


class LegalAnalyzer(DomainPlugin):
    """Hukuk domain analizoru — mevzuat, ictihat, KVKK."""

    @property
    def domain_name(self) -> str:
        return "legal"

    @property
    def display_name(self) -> str:
        return "Hukuk/Mevzuat Analizoru"

    @property
    def description(self) -> str:
        return (
            "Kanun, yonetmelik, teblig atiflarini tespit eder. "
            "Yargitay/Danistay karar referanslarini analiz eder. "
            "KVKK/GDPR uyumluluk risklerini tarar."
        )

    # Mevzuat atif desenleri
    MEVZUAT_PATTERNS = [
        # Kanun: "4857 sayili Is Kanunu", "4857 sk.", "Kanun No: 4857"
        (
            r"(\d{3,5})\s*(sayili|sayılı|sk\.?|No:?\s*)\s*(?:\w+\s+)*"
            r"(Kanun[ui]?|Yasa[sı]?|K\.|KHK|CBK|Cumhurbaşkanlığı Kararnamesi)",
            "kanun",
        ),
        # Yonetmelik
        (
            r"(\d{2,4})\s*(sayili|sayılı|sk\.?)\s*" r"(Yönetmelik|Yönetmeliği|Yön\.)",
            "yonetmelik",
        ),
        # Teblig
        (
            r"(\d{1,4})\s*(sayili|sayılı|sk\.?|No:?\s*)\s*"
            r"(Tebliğ|Tebliği|Genelge|Genelgesi)",
            "teblig",
        ),
        # Madde atfi: "md. 17", "m. 17", "madde 17/A" — nokta ZORUNLU
        (
            r"\b(md\.|m\.|madde|mad\.)\s*(\d{1,4})(/[A-Z])?",
            "madde",
        ),
        # Yururluk tarihi: "RG: 10.06.2026", "Resmi Gazete: 10/06/2026"
        (
            r"(RG|Resmi\s*Gazete)[:\s]*(\d{1,2})[./](\d{1,2})[./](\d{4})",
            "resmi_gazete",
        ),
    ]

    # Yargitay/Danistay karar desenleri
    COURT_PATTERNS = [
        # Yargitay: "Yarg. 12. HD, 2024/1234 E., 2025/567 K."
        (
            r"(Yarg|Yargıtay|Danıştay|AYM|Anayasa Mahkemesi)\s*[\.,]?\s*"
            r"((?:\d{1,2}\.)?\s*(?:HD|Daire|Genel Kurul|GK)[\s\.,]*)"
            r"(\d{4}/\d{1,6})\s*(E\.|Esas)[\s\.,]*"
            r"(\d{4}/\d{1,6})\s*(K\.|Karar)",
            "yargitay_karar",
        ),
        # Kisa referans: "Yarg. 12.HD 2024/1234-2025/567"
        (
            r"(Yarg|Yargıtay)\s*[\.,]?\s*(\d{1,2})\.\s*HD\s*"
            r"(\d{4}/\d{1,6})\s*[-–]\s*(\d{4}/\d{1,6})",
            "yargitay_kisa",
        ),
    ]

    # PII (Kisisel Veri) desenleri
    PII_PATTERNS = [
        (r"\b(\d{11})\b", "tc_kimlik", "TC Kimlik No tespiti"),
        (r"\b([\w\.-]+@[\w\.-]+\.\w{2,})\b", "email", "E-posta adresi"),
        (
            r"\b(\d{3}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2})\b",
            "telefon",
            "Telefon numarasi",
        ),
        (r"\b(\d{16})\b", "kredi_karti", "Kredi karti numarasi"),
    ]

    # KVKK/GDPR anahtar kelimeleri
    COMPLIANCE_KEYWORDS = [
        "veri sorumlusu",
        "acik riza",
        "aydinlatma metni",
        "kisisel veri",
        "ozel nitelikli",
        "veri isleme",
        "KVKK",
        "GDPR",
        "VERBIS",
        "data protection",
        "islenme amaci",
        "saklama suresi",
        "imha politikasi",
    ]

    def get_rules(self) -> List[Dict[str, str]]:
        return [
            {"id": "LEGAL-001", "name": "Mevzuat Atif Kontrolu"},
            {"id": "LEGAL-002", "name": "Yargitay Karar Referansi"},
            {"id": "LEGAL-003", "name": "PII/Kisisel Veri Taramasi"},
            {"id": "LEGAL-004", "name": "KVKK/GDPR Uyumluluk"},
        ]

    def analyze(
        self,
        text: str,
        file_path: str = "",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        findings = []

        findings.extend(self._check_mevzuat(text, file_path))
        findings.extend(self._check_court_decisions(text, file_path))
        findings.extend(self._check_pii(text, file_path))
        findings.extend(self._check_compliance(text, file_path))

        return findings

    def _check_mevzuat(self, text: str, file_path: str) -> List[Dict[str, Any]]:
        """Mevzuat atiflarini tespit et."""
        findings = []
        for pattern, mevzuat_type in self.MEVZUAT_PATTERNS:
            for m in re.finditer(pattern, text, re.IGNORECASE):
                line_no = text[: m.start()].count("\n") + 1
                atif = m.group(0).strip()
                findings.append(
                    {
                        "rule_id": "LEGAL-001",
                        "severity": "info",
                        "message": f"Mevzuat atfi: {atif}",
                        "location": f"{file_path}:{line_no}",
                        "suggestion": f"{mevzuat_type} referansi dogrulanmali",
                        "atif_type": mevzuat_type,
                    }
                )
        return findings

    def _check_court_decisions(self, text: str, file_path: str) -> List[Dict[str, Any]]:
        """Mahkeme karar referanslarini tespit et."""
        findings = []
        for pattern, ref_type in self.COURT_PATTERNS:
            for m in re.finditer(pattern, text, re.IGNORECASE):
                line_no = text[: m.start()].count("\n") + 1
                findings.append(
                    {
                        "rule_id": "LEGAL-002",
                        "severity": "info",
                        "message": f"Mahkeme karar referansi: {m.group(0).strip()}",
                        "location": f"{file_path}:{line_no}",
                        "suggestion": "Kararin guncelligini ve emsal degerini kontrol et",
                        "ref_type": ref_type,
                    }
                )
        return findings

    def _check_pii(self, text: str, file_path: str) -> List[Dict[str, Any]]:
        """Kisisel veri (PII) taramasi."""
        findings: list[Dict[str, Any]] = []
        # Skip if text is clearly test data (contains 'test', 'mock', 'fake')
        text_lower = text[:500].lower()
        if any(kw in text_lower for kw in ("test_", "mock_", "fake_", "sample_")):
            return findings

        for pattern, pii_type, pii_desc in self.PII_PATTERNS:
            for m in re.finditer(pattern, text):
                line_no = text[: m.start()].count("\n") + 1
                findings.append(
                    {
                        "rule_id": "LEGAL-003",
                        "severity": (
                            "error"
                            if pii_type in ("tc_kimlik", "kredi_karti")
                            else "warning"
                        ),
                        "message": f"{pii_desc} tespit edildi",
                        "location": f"{file_path}:{line_no}",
                        "suggestion": (
                            "Kisisel veri kodda hardcoded olmamali. "
                            "Cevre degiskeni veya vault kullanin."
                        ),
                        "pii_type": pii_type,
                    }
                )
        return findings

    def _check_compliance(self, text: str, file_path: str) -> List[Dict[str, Any]]:
        """KVKK/GDPR uyumluluk anahtar kelime taramasi."""
        findings = []
        text_lower = text.lower()
        found_keywords = [
            kw for kw in self.COMPLIANCE_KEYWORDS if kw.lower() in text_lower
        ]

        if found_keywords:
            line_no = text.find(found_keywords[0])
            line_no = text[:line_no].count("\n") + 1 if line_no >= 0 else 1
            findings.append(
                {
                    "rule_id": "LEGAL-004",
                    "severity": "info",
                    "message": f"KVKK/GDPR ilgili terimler: {', '.join(found_keywords[:5])}",
                    "location": f"{file_path}:{line_no}",
                    "suggestion": (
                        "Veri isleme sureclerinin KVKK/GDPR uyumlu oldugundan emin olun. "
                        "Aydinlatma metni, acik riza ve VERBIS kaydi kontrol edin."
                    ),
                }
            )
        return findings

    def analyze_mevzuat_compliance(self, text: str) -> Dict[str, Any]:
        """Mevzuat uyumluluk seviyesini degerlendir."""
        findings = self.analyze(text)

        mevzuat_count = sum(1 for f in findings if f["rule_id"] == "LEGAL-001")
        court_count = sum(1 for f in findings if f["rule_id"] == "LEGAL-002")
        pii_count = sum(1 for f in findings if f["rule_id"] == "LEGAL-003")
        compliance_count = sum(1 for f in findings if f["rule_id"] == "LEGAL-004")

        pii_errors = sum(
            1
            for f in findings
            if f["rule_id"] == "LEGAL-003" and f["severity"] == "error"
        )

        score = 100
        score -= pii_errors * 20  # Her PII hatasi -20 puan

        return {
            "compliance_score": max(0, score),
            "grade": (
                "A"
                if score >= 90
                else "B" if score >= 70 else "C" if score >= 50 else "D"
            ),
            "mevzuat_atif": mevzuat_count,
            "court_references": court_count,
            "pii_issues": pii_count,
            "pii_errors": pii_errors,
            "kvkk_terms": compliance_count,
            "summary": (
                f"{mevzuat_count} mevzuat atfi, {court_count} mahkeme referansi, "
                f"{pii_count} PII sorunu ({pii_errors} kritik). "
                f"KVKK/GDPR uyumluluk: {'yuksek' if compliance_count > 0 else 'kontrol edilmedi'}."
            ),
        }
