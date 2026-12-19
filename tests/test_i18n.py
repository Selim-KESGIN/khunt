"""i18n guard: khunt/ source must stay English (release requirement, 19 Ara).

Fails if any distinctive Turkish token appears in the shipped source.
Legal-citation regexes (Kanun, Yargitay, Teblig, KHK ...) are functional
data patterns: a line containing a raw-string regex marker (r" / r') is
whitelisted.  This file's own token list is Turkish on purpose; the guard
only scans khunt/ (not tests/).

    /home/gm/_python_313_venv/bin/python -m pytest tests/test_i18n.py -q
"""

import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
KAYNAK = KOK / "khunt"

# Distinctive Turkish stems.  Each entry matches itself plus the regular
# Turkish suffix set (vowel-harmony is ignored on purpose — overmatching
# is safe here: any hit must be reviewed).
TEMLER = [
    "aciklama", "acik", "acilir", "acisindan", "aday", "adet", "adim", "adi",
    "agac", "agirlik", "aile", "akis", "aktif", "aktivasyon", "akumulatif",
    "alan", "alin", "alip", "alt", "ama", "anahtar", "ana", "analiz", "ani",
    "ara", "arama", "aranan", "arasi", "arasinda", "artir", "asistan", "asla",
    "atama", "atif", "atla", "ayni", "baglant", "bagimlilik", "bagimsiz",
    "baska", "belleg", "belirli", "benzer", "bilinen", "bilinmeyen", "bilincli",
    "biraz", "bircok", "bircogu", "birlikte", "birik", "birlestir", "bosluk",
    "bos", "bulunama", "bulunmaz", "bulunur", "bulur", "burada", "butun",
    "buyuk", "calisan", "calistir", "cikan", "cikti", "cok", "cogu", "coklu",
    "cunku", "diger", "doldur", "dolusu", "dolusuk", "dusuk", "dusunce",
    "durum", "eger", "ekler", "ekleme", "eksik", "ele", "goreli", "gorev",
    "goster", "guzel", "giris", "girdi", "gizli", "gizle", "gibi", "gider",
    "hazir", "hedef", "herhangi", "hizli", "isim", "islem", "islev", "kapali",
    "kaydet", "kayded", "kaynak", "kelime", "kidemli", "kisa", "kismi",
    "kural", "kosul", "kotu", "kullanim", "kullanan", "kullanil", "kullanir",
    "kullanma", "modul", "mutlak", "okun", "okur", "okuma", "olustur", "olustur",
    "oneri", "onemsiz", "oncelik", "onceden", "onle", "orta", "ortak", "ozet",
    "parca", "rapor", "sadece", "saglik", "skor", "sonraki", "sorgu", "soru",
    "siralama", "sirin", "sirinlik", "sirin", "surec", "surer", "tamam",
    "tarama", "tarar", "tamaml", "tutar", "uyari", "uzun", "verir", "vektor",
    "yanit", "yazil", "yazar", "yazi", "yeterli", "yukari", "yuklen", "yuksek",
    "yavas", "yok", "yonet", "yonetici", "yuzey", "zayif", "zincir", "zyoda",
    "bekleniyor", "cozum", "deger", "degisken", "degisim", "degist", "eski",
    "eslestirme", "etkilemez", "fark", "fonksiyon", "gecerli", "gecersiz",
    "gerekli", "gerekm", "geri", "hata", "ilgili", "on", "onerilen", "ozellik",
    "yeni", "yeni", "yil", "yuz", "yuzde", "yuzey", "yuzles",
]

# Words that are also legitimate English/identifier forms — never flag them.
MASUA = {"on", "ara", "ani", "ada", "adet", "alt", "okur", "sirin", "yil",
         "yuz", "zyoda", "sirinlik", "yuzles"}

# Function words the mechanical pass left behind — now guarded too.
TEMLER += [
    "bir", "icin", "ile", "degil", "hic", "daha", "yani", "diye", "oysa",
    "bulgu", "yuklu", "cakism", "belirtilm", "ediliyor", "yapiliyor", "verilir",
    "kapat", "askiya", "askida", "bulunama",
    "veya", "yok", "ana", "ama",
]

# Exact English words the stems would otherwise overmatch.
INGILIZCE = {"module", "modules", "main", "it", "a", "none", "little", "area"}

SUFFIX = r"(lar|ler|da|de|ta|te|dan|den|tan|ten|nin|un|nun|ya|ye|yi|yu|si|su|la|le|ca|ce|yi|yu|in|an|en|n|s|a|e|i|u|ü|o)*\b"

DESEN = re.compile(
    r"\b(" + "|".join(sorted(set(TEMLER) - MASUA)) + r")" + SUFFIX,
    re.IGNORECASE,
)


def _raw_regex_satiri(satir: str) -> bool:
    """Legal-citation regexes (r"...") are functional data; Turkish is fine."""
    return 'r"' in satir or "r'" in satir


def test_source_is_english():
    """khunt/ sources must not contain distinctive Turkish words."""
    ihlaller = []
    for dosya in sorted(KAYNAK.rglob("*.py")):
        if "__pycache__" in str(dosya):
            continue
        for num, satir in enumerate(
            dosya.read_text(encoding="utf-8").splitlines(), 1
        ):
            if _raw_regex_satiri(satir):
                continue
            eslesme = DESEN.search(satir)
            if eslesme and eslesme.group(0).lower() not in INGILIZCE:
                ihlaller.append(
                    f"{dosya.relative_to(KOK)}:{num}: {eslesme.group(0)}"
                )
    assert not ihlaller, (
        f"{len(ihlaller)} Turkish word(s) remain:\n" + "\n".join(ihlaller[:25])
    )
