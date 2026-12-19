#!/usr/bin/env python3
"""i18n faz 2: kalan Turkce satirlar (hukuk regex'leri kasitli olarak disarida).

Kullanim: /home/gm/_python_venv/bin/python tmp/i18n_lib2.py
"""

from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "lib"

CEVIRI: dict[str, str] = {
    'f\'{mod}.py\' için test dosyası bulunamadı: tests/test_{mod}.py",':
        'f"no test file for \'{mod}.py\': tests/test_{mod}.py",',
    'f"Public async fonksiyon \'{node.name}()\' docstring içermiyor",':
        'f"public async function \'{node.name()}\' has no docstring",',
    'f"Public fonksiyon \'{node.name}()\' docstring içermiyor",':
        'f"public function \'{node.name()}\' has no docstring",',
    'f"Public sınıf \'{node.name}\' docstring içermiyor",':
        'f"public class \'{node.name}\' has no docstring",',
    'f"Test fonksiyonu \'{node.name}()\' \'test_\' ile başlamıyor"':
        'f"test function \'{node.name()}\' does not start with \'test_\'"',
    'name="Eksik DEVIATION formatı"': 'name="malformed DEVIATION format"',
    'name="Onaysız kural ihlali"': 'name="unapproved rule violation"',
    "query: Kullanıcı sorgusu": "query: user query",
    "RAGEngine instance oluşturur.": "Create a RAGEngine instance.",
    '"""Rate limit kontrolu. (sayi, limit aşıldı, limit anahtari) dondurur."""':
        '"""Check the rate limit; returns (count, exceeded, limit key)."""',
    '"""Relevan kod parçaları bulunamadığında."""':
        '"""Raised when no relevant code pieces are found."""',
    '"""Request\'ten JWT token\'ı cek.': '"""Extract the JWT token from the request.',
    'result += f"\\n\\n[LLM devre dışı. LLM URL: {self.cfg.llm.base_url}]"':
        'result += f"\\n\\n[LLM disabled. LLM URL: {self.cfg.llm.base_url}]"',
    "- results: Bulunan kod parçacıkları": "- results: found code pieces",
    "return  # Atama içinde — filtreleme":
        "return  # inside an assignment — filter it",
    'return "Index boş veya eşleşen kod bulunamadı.\\nÖnce: python cli.py index /path/to/project"':
        'return "index is empty or no matching code found.\\nfirst: python cli.py index /path/to/project"',
    'return "Sorgu boş olamaz."': 'return "query must not be empty."',
    "# Rich çıktı": "# rich output",
    "root logger ise bu modül tarafından yapılandırılır.":
        "the root logger is configured by this module.",
    '"""Root logger\'i yapılandırır.': '"""Configure the root logger.',
    "RTX 5090 32GB VRAM için optimize edilmiştir.":
        "Optimized for the RTX 5090 32 GB VRAM.",
    "RuntimeError: Indexer kapatılamıyorsa":
        "RuntimeError: when the indexer cannot be closed",
    "# Sadece Expr veya tuple/list içindeki string'leri filtrele, atama yapılanları değil":
        "# filter only strings inside Expr or tuple/list, not assigned ones",
    "# Sadece kod satırlarını tara (yorum/docstring değil)":
        "# scan only code lines (not comments/docstrings)",
    "sampling_rate: 0-1 arası sampling oranı (1.0 = tüm trace'ler).":
        "sampling_rate: sampling ratio 0-1 (1.0 = all traces).",
    "SEC-001: PII sızıntı            SEC-003: Hardcoded secret":
        "SEC-001: PII leak                SEC-003: hardcoded secret",
    'self._results[ad] = _fail("hedef yok (Faz 2 sonucu boş)")':
        'self._results[ad] = _fail("no target (empty Phase 2 result)")',
    "service_name: Servis adı (trace'lerde görünür).":
        "service_name: service name (shown in traces).",
    'signature: str = Field(default="", description="Fonksiyon imzası")':
        'signature: str = Field(default="", description="Function signature")',
    '"""Singleton pattern: Tüm modüller aynı embedder örneğini paylasir.':
        '"""Singleton pattern: all modules share the same embedder instance.',
    '"""Skora göre harf notu döner."""': '"""Return a letter grade for the score."""',
    '"""Skorlama ağırlıklarını YAML şemadan yükler."""':
        '"""Load scoring weights from the YAML schema."""',
    '"""Skor rengini döner."""': '"""Return the color for a score."""',
    "# Sonraki 3-5 satırda Sebep, Alternatif, Onay ara":
        "# look for Reason, Alternative, Approval in the next 3-5 lines",
    "# Sonraki satırlarda eksik alan kontrolü":
        "# check for missing fields in the following lines",
    "Sorguya RAG tabanlı yanıt üretir.": "Answer a query using RAG.",
    '"""Standard hata formatı — tutarlı error response."""':
        '"""Standard error format — consistent error responses."""',
    "# StandardsChecker — Ana Birleştirici Sınıf":
        "# StandardsChecker — main aggregator class",
    'start_line: int = Field(..., ge=1, description="Başlangıç satırı")':
        'start_line: int = Field(..., ge=1, description="Start line")',
    '"stderr": f"{name} bulunamadı",': '"stderr": f"{name} not found",',
    '"stderr": f"{name} zaman aşımına uğradı",':
        '"stderr": f"{name} timed out",',
    "# String literal içeren satırları atla (false positive: RULES tanımları)":
        "# skip lines containing string literals (avoid false positives: RULES definitions)",
    '"""String literalleri ve rules tanımlarını tarayan AST gezgini."""':
        '"""AST visitor scanning string literals and rule definitions."""',
    'suggestion="DEVIATION yorumu ekleyin veya ihlali düzeltin.",':
        'suggestion="add a DEVIATION comment or fix the violation.",',
    'suggestion="Lazy import kullanın veya ortak arayüze çıkarın.",':
        'suggestion="use a lazy import or extract a shared interface.",',
    'suggestion="Sebep, Alternatif, Onay alanlarını ekleyin.",':
        'suggestion="add the Reason, Alternative and Approval fields.",',
    'summary="Kapsamlı rapor"': 'summary="comprehensive report"',
    't.add_column("Açıklama", style="dim")': 't.add_column("Description", style="dim")',
    '"""Tanımlanıp kullanılmayan degiskenleri bul."""':
        '"""Find variables that are defined but never used."""',
    '"""Tanımlanmadan once kullanilan degiskenleri bul."""':
        '"""Find variables used before definition."""',
    '"""Tek bir dosyadaki güvenlik ihlallerini döner."""':
        '"""Return the security violations in a single file."""',
    '"""Tek bir dosyadaki tüm AI standart ihlallerini döner."""':
        '"""Return all AI-standard violations in a single file."""',
    '"""Tek bir kod parçasının metadata\'sı."""':
        '"""Metadata of a single code piece."""',
    '"""Tek bir kod parçasını tüm bug pattern\'lerine karşı tara."""':
        '"""Scan a single code piece against all bug patterns."""',
    '"""Tek bir önerinin detaylarını ekrana yazdırır."""':
        '"""Print the details of a single suggestion."""',
    '"""Tek bir öneriyi hedef dosyaya uygular."""':
        '"""Apply a single suggestion to the target file."""',
    "TEST-001: Test yazılmamış       TEST-003: AAA pattern":
        "TEST-001: missing tests           TEST-003: AAA pattern",
    "TEST-002: Test isimlendirme     TEST-004: Modül eşleşmesi":
        "TEST-002: test naming             TEST-004: module mapping",
    "# Test dosyalarında placeholder taraması yapma (test verileri false positive)":
        "# skip placeholder scanning in test files (test data causes false positives)",
    "# Test dosyalarını atla (test verileri false positive oluşturur)":
        "# skip test files (test data causes false positives)",
    '"Test dosyası oluşturun.",': '"create a test file.",',
    "test etme, ice/dişa aktarma.": "testing, import/export.",
    "__test__ = False  # pytest: bu sınıf test sınıfı değil":
        "__test__ = False  # pytest: this class is not a test class",
    '"""Test isimlendirme kuralları kontrolü (TEST-002)."""':
        '"""Test naming rules check (TEST-002)."""',
    '"""test_standards.md kurallarına uygunluk denetleyicisi."""':
        '"""Compliance checker for test_standards.md."""',
    "# Test standards — test dizini taraması":
        "# Test standards — test directory scan",
    "top_k: Arama için maksimum sonuç sayısı":
        "top_k: maximum number of results for search",
    "top_k: Döndürülecek maksimum sonuç sayısı":
        "top_k: maximum number of results to return",
    "_total_kloc = 23  # yaklaşık proje boyutu  # noqa: F841":
        "_total_kloc = 23  # approximate project size  # noqa: F841",
    '"""Tracing yoksa boş context manager."""':
        '"""Empty context manager when tracing is unavailable."""',
    't = Table(title="🐛 Bug Taraması")': 't = Table(title="🐛 Bug Scan")',
    't = Table(title=f"🔒 Hukuk/Mevzuat Tarama Sonuçları ({target_desc})")':
        't = Table(title=f"🔒 Legal/Regulatory Scan Results ({target_desc})")',
    '"""Tum analiz servislerinin singleton yöneticisi."""':
        '"""Singleton manager for all analysis services."""',
    "Tum analiz servislerinin singleton yöneticisi. Her servis bir kez":
        "Singleton manager for all analysis services. Each service is created once",
    '"""Tum konfigürasyonlarin birlesimi."""':
        '"""Union of all configurations."""',
    '"""Tüm coding rules uygunluk denetimini birleştirir.':
        '"""Aggregate all coding-rules compliance checks.',
    '"""Tüm metadata chunk\'larını içeren kapsayıcı."""':
        '"""Container holding all metadata chunks."""',
    '"""Tüm proje dosyalarını tarar, tüm ihlalleri döner."""':
        '"""Scan all project files and return every violation."""',
    '"""Tüm projeyi analiz eden işleyici."""': '"""Handler that analyzes the whole project."""',
    '"""Tüm review protokol ihlallerini döner."""':
        '"""Return all review-protocol violations."""',
    '"""Tüm test standart ihlallerini döner."""':
        '"""Return all test-standard violations."""',
    "use_llm: LLM kullanmak için True": "use_llm: True to use the LLM",
    '"""Uygulanacak doğrulanmış öneri listesini hazırlar."""':
        '"""Prepare the list of validated suggestions to apply."""',
    "Validation, serialization ve IDE desteği sağlar.":
        "Provides validation, serialization and IDE support.",
    "ValueError: Geçersiz method parametresi":
        "ValueError: invalid method parameter",
    "ValueError: Geçersiz path parametresi":
        "ValueError: invalid path parameter",
    "ValueError: LLM kullanılamıyorsa ve use_llm=True ise":
        "ValueError: when the LLM is unavailable and use_llm=True",
    "# Varsayılan: metadata'dan tara": "# default: scan from metadata",
    '"""Vektor sayisi IVF eşiğini aşmışsa True döner."""':
        '"""Return True when the vector count exceeds the IVF threshold."""',
    "# veya endpoint bazında:": "# or per endpoint:",
    "visit_Expr = _add_lines  # docstring'ler de Expr — ama altındaki Constant kontrol edilmeli":
        "visit_Expr = _add_lines  # docstrings are Expr too — the Constant below must be checked",
    "vLLM sunucusu ayri bir surecte calisir; bu modül":
        "the vLLM server runs in a separate process; this module",
    '"""YAML kural şemasını yükler, RuleDefinition dict olarak döner."""':
        '"""Load the YAML rule schema and return it as a RuleDefinition dict."""',
    '"""YAML schema\'dan yüklenen kural tanımı."""':
        '"""Rule definition loaded from the YAML schema."""',
    "Yapılandırılmış logger.": "Configured logger.",
    "# Yapılandırma Hataları": "# Configuration errors",
    '"""Yapılandırma hataları."""': '"""Configuration errors."""',
    '"""Yorum ve docstring olmayan kod satırlarının tespiti."""':
        '"""Detect code lines that are neither comments nor docstrings."""',
    '"🟠 Yüksek"': '"🟠 High"',
}


def main() -> int:
    """Sozlugu satir bazinda (strip + ayni girinti) lib/*.py dosyalarina uygula."""
    degisen = 0
    for dosya in LIB.rglob("*.py"):
        if "__pycache__" in str(dosya):
            continue
        satirlar = dosya.read_text(encoding="utf-8").splitlines(keepends=True)
        eski = list(satirlar)
        for i, satir in enumerate(satirlar):
            son = satir.rstrip("\n")
            girinti = len(son) - len(son.lstrip())
            anahtar = son.strip()
            if anahtar in CEVIRI:
                satirlar[i] = " " * girinti + CEVIRI[anahtar] + "\n"
        if satirlar != eski:
            dosya.write_text("".join(satirlar), encoding="utf-8")
            degisen += 1
    print(f"dosya degisti: {degisen}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
