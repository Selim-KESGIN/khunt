# kscan — LLM'siz kod istihbaratı

🇬🇧 [English](README.md) · 🇹🇷 Türkçe

**Tanıtım.** Kalite araçları genellikle iki tülden biridir: ya LLM'siz ve yüzeysel
(desen eşleştirmesi), ya da LLM'li ama pahalı, yavaş ve **her koşumda farklı sonuç
veren**. kscan bu ikisini ayırır: 26 deterministik analizör AST ve veri akışı üzerinde
çalışır — **aynı kod, aynı sonuç** — ve büyük dil modeli yalnızca istediğinde, tek
bir bayrakla (`KSCAN_LLM=1`) semantik iş için devreye girir. 339 dosyalık bir proje
0,7 saniyede indekslenir; kod değişmediğinde 26 analizörlük tam tarama **0,5 saniye**
sürer. CI'a SARIF 2.1.0 verirsiniz; baseline'la yalnız yeni bulguları görürsünüz.

*English.* kscan is an LLM-optional code-intelligence CLI for Python projects:
26 deterministic analyzers (bugs, OWASP, dataflow, CFG, clones, impact,
architecture, risk), BM25/FAISS search, SARIF/baseline/diff output for CI, and a
YAML rule library. Same code → same findings; full scan of 339 files in 9-16 s,
0.5 s from cache. LLM features are opt-in (`KSCAN_LLM=1`). MIT licensed.

## Kurulum

```bash
# Python 3.13 (bu makinede: /home/gm/_python_313_venv, uv kilitli)
/home/gm/_python_313_venv/bin/pip install -r requirements.txt

# Launcher (PATH):
#   ~/.local/bin/kscan -> /home/gm/_kscan/kscan.py
```

## Hızlı başlangıç

```bash
kscan index /abs/proje            # BM25 + FAISS index (339 dosya ~0,7 sn)
kscan bugs                        # bug özeti (tum proje)
kscan bugs fonk_adi               # tek fonksiyonun buglari
kscan full-scan /abs/proje        # 26 analizör, paralel (~9-16 sn)
kscan search "retry mantigi"      # BM25 arama (index gerektirir)
kscan rules --list                # kural kitaplığı
kscan status                      # sistem durumu
kscan --version                   # surum
kscan --help                      # 62 komut
```

Hedef yollar **mutlak** verilir. Veri dizinleri `/home/gm/_kscan/data/` altındadır.

## Özellikler (Specs)

### Komutlar — 62, `--help` içinde açıklamalarıyla

| Kategori | Komutlar |
|---|---|
| **İndeks & arama** | `index` `stats` `search` `files` `status` `history` `projects` `profiles` |
| **Tarama & kalite** | `bugs` `bug-scan` `lint` `owasp` `standards` `rules` `validate` `analyze` `full-scan` `quick-scan` |
| **Grafik & etki** | `graph` `arch` `architect` `depgraph` `xref` `impact` `dataflow` `cfg` `clones` `patterns` `insights` `smart-risk` `predict` `perf` `feature` `trend` `benchmark` |
| **Rapor & belge** | `report` `brief` `docs` `autodoc` `pdf-report` `pro-report` `dashboard` `resource` |
| **RAG & LLM** | `ask` `interpret` `review` `refactor` `self-consistency` `self-perfect` `advisor` `enrich` `prompts` `chain` `domain` `like` |
| **Git & yedek** | `git` `backup` |
| **Arayüz** | `serve` (REST API) `watch` `repl` |
| **Diğer** | `legal` `testgen` |

### Tam tarama analizörleri (`full-scan`, 26)

Faz 1 (proje geneli, paralel): `bug_scanner` · `owasp_scanner` · `standards_checker`
· `custom_rules` · `clone_detector` · `patterns` · `architect` · `depgraph`
· `insights` · `legal_analyzer` · `git_intel` · `feature_analyzer` · `benchmark`/`trend`
Faz 2 (cross-risk, paralel): 5 analizör × top-N fonksiyon → risk sıralaması
Faz 3 (hedef bazlı): `dataflow` · `cfg_analyzer` · `xref` · `impact` · `testgen` · `smart_risk`
Faz 4 (LLM açıkken): `ai_interpreter` · `self_consistency`

### Kural envanteri

| Kural kaynağı | Sayı |
|---|---|
| BugScanner `_check_*` | 33 (28 aktif), 12+ CWE |
| Standartlar | 25 |
| OWASP Top 10 | 10 sınıf |
| Özel YAML kuralları (`data/rules/`) | 15 starter, sınırsız genişletilebilir |
| **Toplam** | **87** |

### Çıktı biçimleri

Konsol (renkli, `rich`) · `--json` · **SARIF 2.1.0** (`--sarif`) · PDF (`pdf-report`)
· pro-report (HTML) · baseline diff (`--baseline`) · makine-dostu exit kodları
(0 temiz / 1 hata / 2 geçersiz girdi).

## CI / IDE entegrasyonu

```bash
kscan full-scan /abs/proje --sarif            # SARIF 2.1.0 (GitHub Code Scanning)
kscan full-scan /abs/proje --save-baseline    # referans kaydet
kscan full-scan /abs/proje --baseline         # yalnız YENİ bulgular
kscan full-scan /abs/proje --strictness 8     # güven eşiği (aşağıda)
kscan full-scan /abs/proje --base HEAD~1      # diff modu (git)
```

`--strictness` seviyeleri: **9** error+CWE/CVSS≥9 · **8** error · **7** warning+yüksek
risk · **5** warning · **3** info · **1** belirsiz (varsayılan: hepsi).

## LLM katmanı (opsiyonel) ve gizlilik

Varsayılan **kapalı** — tarama LLM'siz, hızlı ve deterministiktir; **veriniz
makineden çıkmaz**. LLM açıldığında yalnız `ask`/`files` gibi semantik komutlar
`LLM_BASE_URL`'e istek atar.

```bash
KSCAN_LLM=1 kscan ask "hata yönetimi nerede?"   # RAG sorusu
KSCAN_LLM=1 kscan files "retry mantigi"         # doğal dilde dosya sıralaması
```

## Çoklu proje (profiller)

Her proje kendi adlandırılmış indeksinde yaşar; indeksler birbirini ezmez:

```bash
kscan profiles create proje-a /abs/proje-a
kscan profiles switch proje-a
kscan --profile proje-a index /abs/proje-a
kscan profiles delete proje-a
kscan projects                    # kayıtlı projeler
```

## serve — REST API

```bash
kscan serve                       # 127.0.0.1:8001 (--host/--port ile değişir)
```

Kimlik doğrulama: `CODE_RAG_API_KEY` ortam değişkeni (veya `?api_key=`);
**varsayılan anahtar `code-rag-pro-dev-key`'dir — üretimde değiştirin.**

## Ortam değişkenleri

| Değişken | Anlamı | Varsayılan |
|---|---|---|
| `KSCAN_LLM` | `1` ise LLM katmanı açık | kapalı |
| `LLM_BASE_URL` | OpenAI-uyumlu sunucu adresi | `http://localhost:8080/v1` |
| `LLM_MODEL` | sunucudaki model adı | sunucuya göre |
| `EMBEDDER_MODEL` | embedding modeli yolu/adı | yerel BGE-M3 → HF cache |
| `KSCAN_BACKUP_DIR` | `self-perfect` yedek dizini | `/home/gm/_project_backups` |
| `CODE_RAG_API_KEY` | `serve` API anahtarı | `code-rag-pro-dev-key` |

## Global bayraklar

`--profile AD` (profil seç) · `--config DOSYA` (env/`KEY=DEĞER` dosyası yükler) ·
`--verbose/-v` · `--quiet/-q` · `--version`

## Performans (RTX 5090, 28 çekirdek — ölçülmüş)

| İşlem | Süre |
|---|---|
| `index` (339 dosya / 2776 chunk) | 0,7 sn |
| `full-scan` (26 analizör, paralel) | 9-16 sn |
| `full-scan` (kod değişmedi, önbellek) | 0,5 sn |
| `search` (BM25-only) | ~2 sn |

## Kural kitaplığı

Kurallar kod değil **veri**: `data/rules/*.yaml` yeter.

```yaml
- id: "MY-RULE-001"
  severity: "warning"
  type: "regex"
  pattern: "eval\\("
  message: "eval() kullanimi"
```

## Tuzağalar ve sorun giderme

- **`watch .` dikkat:** CWD'yi yeniden indeksler ve `data/`'daki **aktif proje
  indeksini ezer**. `watch` yerine `--profile` kullanın.
- **Bloklayan komutlar:** `serve`, `watch`, `repl` geri dönmez; ayrı terminalde
  çalıştırın.
- **Bayat kilit:** çökme sonrası `data/*.lock` kalırsa silin (indeks 0,7 sn'de
  yeniden kurulur).
- **Veri temizliği:** `data/` altındakiler üründür — silinirse `index` ile yeniden
  kurulur; `data/rules/` ve `data/profiles/` hariç.
- **FAISS yoksa** uyarı verir, BM25-only devam eder (arama çalışır).
- **LLM kapalıyken** `ask`/`files`/`self-consistency` dürüst hata verir.

## Geliştirme

```bash
/home/gm/_python_313_venv/bin/python -m pytest tests/ -q     # testler
# lint zinciri (e01): isort -> ruff --fix -> black -> mypy (/home/gm/_python_venv/bin)
```

## Bilinen sınırlar

- Yalnız **Python** hedefler (index kapsamı `*.py`).
- **Python 3.13** doğrulanmıştır; 3.14 test edilmemiştir.
- `self-perfect` hedef dosyaları **yeniden yazar**; ayrı çalıştırılır.
- `git_intel` yalnız git depolarında; `trend` benchmark geçmişi ister.
- Linux/macOS (launcher bash; Windows desteklenmez).

## Lisans

**MIT** — ücretsiz kullanım, değişiklik ve dağıtım serbest; tek şart **telif
satırının (`Copyright (c) 2026 Selim Keskin`) korunmasıdır**. Ayrıntı:
[`LICENSE`](LICENSE).

## Kaynak ve geçmiş

Çekirdek: `_test_only` (code-rag-pro v9.1.0) → `lib/` kuratlı kopya.
Değişim günlüğü: [`CHANGELOG.md`](CHANGELOG.md) · Düzeltme geçmişi:
`docs/kscan_duzeltme_gecmisi.md` · Plan: `docs/kscan_plani.md` · Tanıtım: `docs/index.tr.html` (İngilizce: `docs/index.html`) ·
`docs/index.html`.
