#!/usr/bin/env python3
"""i18n: argparse help metinlerini Turkce -> Ingilizce cevirir (tek seferlik).

Kullanim: /home/gm/_python_venv/bin/python tmp/i18n_help.py
Girinti: lib/ altindaki .py dosyalarinda persize help="..." aynilarini sozlukten
cevirir; eslesmeyen kalanlari raporlar (d05: sessiz birakmaz).
"""

from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "lib"

CEVIRI: dict[str, str] = {
    "AI yorumlayici": "AI interpreter",
    "Akilli CFG analizi": "Smart CFG analysis",
    "Akilli risk skorlamasi": "Smart risk scoring",
    "Aktif profil": "Active profile",
    "Aktif proje": "Active project",
    "Arama sorgusu": "Search query",
    "Atlanacak analizorler (virgulle)": "Analyzers to skip (comma-separated)",
    "Bagimlilik grafigi": "Dependency graph",
    "Belirli desen": "Specific pattern",
    "Bug/degisiklik tahmini": "Bug/change prediction",
    "Bug taraması": "Bug scan",
    "Bug taraması (kisa)": "Bug scan (short)",
    "Bu taramayi referans olarak kaydet (varsayilan: data/baseline.json)":
        "Save this scan as a reference (default: data/baseline.json)",
    "Cache istatistikleri": "Cache statistics",
    "Cache temizle": "Clear cache",
    "Churn analizi": "Churn analysis",
    "Cikti dizini": "Output directory",
    "Coklu proje yonetimi": "Multi-project management",
    "Config dosyasi (env/KEY=DEGER formati)": "Config file (env KEY=VALUE format)",
    "Cross-analyzer analiz": "Cross-analyzer analysis",
    "Cross-reference: karsili referans": "Cross-reference",
    "Debounce suresi (sn)": "Debounce time (seconds)",
    "Detayli analiz raporu": "Detailed analysis report",
    "Diff/merge-review modu: yalniz <REF>..calisma-agaci arasinda degisen .py "
    "dosyalarini tara (git repo; ornek: --base HEAD~1, --base main)":
        "Diff / merge-review mode: scan only .py files changed between <REF> and "
        "the working tree (git repo; e.g. --base HEAD~1, --base main)",
    "Dizin istatistikleri": "Index statistics",
    "Dogal dilde dosya siralamasi (BGE-M3; 'bu soruyla ilgili dosyalar?')":
        "Natural-language file ranking (BGE-M3; e.g. 'which files relate to this?')",
    "Dogal dil sorgusu (orn. 'retry mantigi nerede?')":
        "Natural-language query (e.g. 'where is the retry logic?')",
    "Dogrulama yap": "Run validation",
    "Dokumantasyon olustur": "Generate documentation",
    "Domain plugin yonetimi": "Domain plugin management",
    "Donuscek dosya sayisi": "Number of files to return",
    "Dosya/dizin tara": "Scan file/directory",
    "Dosya, fonksiyon veya 'all'": "File, function or 'all'",
    "Dosya izleyici + otomatik re-index": "File watcher + automatic re-index",
    "Dosya veya fonksiyon": "File or function",
    "Dosya veya fonksiyon tara": "Scan file or function",
    "Dosya veya modul": "File or module",
    "Dosya yolu": "File path",
    "Etki alan analizi": "Domain analysis",
    "Eylem": "Action",
    "Faydali degil": "Not useful",
    "Feature bagimliliklari": "Feature dependencies",
    "Feature karsilastirmasi": "Feature comparison",
    "Flake8 atla": "Skip Flake8",
    "Flake8 + Mypy denetleme": "Flake8 + Mypy check",
    "Fonksiyon": "Function",
    "Fonksiyon adi": "Function name",
    "Fonksiyon analiz (complexity, coverage, etc.)":
        "Function analysis (complexity, coverage, etc.)",
    "Fonksiyon veya 'all'": "Function or 'all'",
    "Fonksiyon veya dosya": "Function or file",
    "Gelistirme onerileri": "Development suggestions",
    "Gercek tam tarama (26 analizor)": "Real full scan (26 analyzers)",
    "Git analizi": "Git analysis",
    "Git blame": "Git blame",
    "Git history": "Git history",
    "Guen esigi 1-9 (varsayilan 1=hepsi); yalniz >=N seviye SARIF'e girer":
        "Confidence threshold 1-9 (default 1=all); only findings >=N go to SARIF",
    "Hariç tutulan dizin/dosyalar": "Excluded directories/files",
    "Hariç tutulan dosyalar": "Excluded files",
    "Hedef fonksiyon veya 'all'": "Target function or 'all'",
    "Hedef (fonksiyon veya dosya)": "Target (function or file)",
    "Hedef (fonksiyon veya file:path.py)": "Target (function or file:path.py)",
    "Hizli tarama + rapor": "Quick scan + report",
    "Inline kod metni": "Inline code text",
    "Interaktif shell": "Interactive shell",
    "Izenecek dizin": "Directory to watch",
    "JSON cikti": "JSON output",
    "Karlastirma icin 2. fonksiyon": "Second function for comparison",
    "Karmasiklik trendi": "Complexity trend",
    "Kaynak analizi": "Source analysis",
    "Kaynak dizin": "Source directory",
    "Klon kod tespiti": "Clone detection",
    "Kod ara": "Search code",
    "Kod desen tespiti": "Code pattern detection",
    "Kod dizinini olustur": "Build the code index",
    "Kod gorunurluk": "Code visibility",
    "Kod inceleme": "Code review",
    "Kod metni": "Code text",
    "Kod standartlari kontrolu": "Code standards check",
    "Kural dosyasi yukle": "Load rule file",
    "Kural filtresi (virgulle)": "Rule filter (comma-separated)",
    "Kurallari listele": "List rules",
    "Kural zinciri": "Rule chain",
    "KVKK/GDPR uyumluluk raporu": "KVKK/GDPR compliance report",
    "Lisans/uyumluluk analizi": "License/compliance analysis",
    "LLM ile analiz": "Analyze with LLM",
    "LLM prompt sablonlari": "LLM prompt templates",
    "Maks satır uzunluğu": "Max line length",
    "MD rapor cikti dosyasi": "Markdown report output file",
    "Metadata yolu (varsayilan: ./data/code_metadata.json)":
        "Metadata path (default: ./data/code_metadata.json)",
    "Mimari analiz": "Architecture analysis",
    "Mimari oneriler": "Architecture suggestions",
    "Modul veya dosya": "Module or file",
    "Mypy atla": "Skip Mypy",
    "Mypy strict mode": "Mypy strict mode",
    "Onerileri uygula": "Apply suggestions",
    "Otomatik dokumantasyon": "Automatic documentation",
    "Otomatik düzelt (black + isort)": "Auto-fix (black + isort)",
    "OWASP güvenlik taraması": "OWASP security scan",
    "Oy sayisi (n_votes)": "Number of votes (n_votes)",
    "Ozel kural motoru": "Custom rule engine",
    "Ozet kod aciklamasi": "Brief code explanation",
    "Paralel analiz": "Parallel analysis",
    "PDF rapor olustur": "Generate PDF report",
    "Performans benchmark": "Performance benchmark",
    "Performans optimizasyon onerileri": "Performance optimization suggestions",
    "Plugin devre disi birak": "Disable plugin",
    "Plugin etkinlestir": "Enable plugin",
    "Plugin ile analiz": "Analyze with plugin",
    "Plugin ile tarama": "Scan with plugin",
    "Pluginleri listele": "List plugins",
    "Profesyonel cok formatli rapor": "Professional multi-format report",
    "Profile gec": "Switch profile",
    "Profilleri listele": "List profiles",
    "Profil olustur": "Create profile",
    "Profil sil": "Delete profile",
    "Profil yonetimi": "Profile management",
    "Proje dizini": "Project directory",
    "Proje ekle": "Add project",
    "Projeleri listele": "List projects",
    "Proje profili": "Project profile",
    "Proje sil": "Delete project",
    "Proje yedekleme": "Project backup",
    "Proje yolu": "Project path",
    "Prompt duzeyinde geri bildirim": "Prompt-level feedback",
    "RAG soru-cevap": "RAG question answering",
    "Rapor cikti dosyasi": "Report output file",
    "Refactoring oneri dogrulama": "Refactoring suggestion validation",
    "Refactoring onerileri": "Refactoring suggestions",
    "Referans taramayla karsilastir (yeni sorunlari vurgular); yol verilmezse "
    "data/baseline.json":
        "Compare against a reference scan (highlights new findings); "
        "defaults to data/baseline.json",
    "REST API baslat": "Start the REST API",
    "Risk by churn": "Risk by churn",
    "Sablonlari listele": "List templates",
    "Sablonu goster": "Show template",
    "Saglik paneli": "Health dashboard",
    "SARIF 2.1.0 raporu yaz (yol verilmezse rapor yanina .sarif)":
        "Write a SARIF 2.1.0 report (defaults to .sarif next to the report)",
    "Satir numarası": "Line number",
    "Self-consistency: LLM tutarlilik kontrolu":
        "Self-consistency: LLM consistency check",
    "Self-perfect: kod kendini iyilestirir": "Self-perfect: self-healing code",
    "Sistem durumu": "System status",
    "Skor alt siniri (0.4+ = guclu)": "Score lower bound (0.4+ = strong)",
    "Sonuc limiti": "Result limit",
    "Sonuc on bellegini kullanma (zorla taze tarama)":
        "Skip the result cache (force a fresh scan)",
    "Sorgu gecmisi": "Query history",
    "Soru": "Question",
    "Tahmin tipi": "Prediction type",
    "Tek dizin denetle": "Check a single directory",
    "Tek dosya denetle": "Check a single file",
    "Tek feature analizi": "Single feature analysis",
    "Test olusturucu": "Test generator",
    "Top N riskli fonksiyon": "Top N riskiest functions",
    "Trend analizi goster": "Show trend analysis",
    "Veri akis analizi": "Data-flow analysis",
    "Worker sayisi": "Number of workers",
    "Yalniz 5 cross-risk analizor (eski full-scan)":
        "Only the 5 cross-risk analyzers (legacy full-scan)",
    "Yazar istatistikleri": "Author statistics",
    "Yedek dizini": "Backup directory",
    "Zengin baglam analizi": "Rich context analysis",
    "Code-RAG Pro — Akıllı Kod Analizi ve RAG Sistemi":
        "Code-RAG Pro (khunt) — smart code analysis & RAG system",
}


def main() -> int:
    """Sozlugu lib/ altindaki help='...' aynilarina uygula; kalanlari bildir."""
    degisen = 0
    for dosya in LIB.rglob("*.py"):
        if "__pycache__" in str(dosya):
            continue
        metin = eski = dosya.read_text(encoding="utf-8")
        for tr, en in CEVIRI.items():
            metin = metin.replace(f'help="{tr}"', f'help="{en}"')
            metin = metin.replace(f"description='{tr}'", f"description='{en}'")
            metin = metin.replace(f'description="{tr}"', f'description="{en}"')
        if metin != eski:
            dosya.write_text(metin, encoding="utf-8")
            degisen += 1
    print(f"dosya degisti: {degisen}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
