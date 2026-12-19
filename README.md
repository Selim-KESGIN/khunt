# kscan — LLM'siz kod istihbaratı

Aynı soruyu tekrar tekrar sormadan, bir Python kod tabanını **deterministik** olarak tarar:
bug, OWASP, standart, kopya, veri akışı, çağrı grafiği, etki alanı, mimari ve risk skoru.
Büyük dil modeli **varsayılan olarak yoktur**; semantik işi istersen bir LLM'e bağlayabilirsin.

## Kurulum

```bash
# Python 3.13 (bu makinede: /home/gm/_python_313_venv, uv kilitli)
/home/gm/_python_313_venv/bin/pip install -r requirements.txt

# Launcher (PATH):
#   ~/.local/bin/kscan -> /home/gm/_krag-v3/tools/kscan/kscan.py
```

## Hızlı başlangıç

```bash
kscan index /abs/proje            # BM25 + FAISS index (339 dosya ~0,7 sn)
kscan bugs /abs/proje             # bug taraması
kscan full-scan /abs/proje        # 26 analizör, paralel (~9-16 sn)
kscan full-scan /abs/proje --fast # yalnız 5 cross-risk analizör
kscan search "retry mantigi"      # BM25 arama (index gerektirir)
kscan rules --list                # kural kitapligi (built-in + data/rules/)
kscan status                      # sistem durumu
kscan --help                      # 56+ alt komut
```

Hedef yollar **mutlak** verilir. Veri dizilari `tools/kscan/data/` altindadir.

## CI / IDE entegrasyonu

```bash
kscan full-scan /abs/proje --sarif            # SARIF 2.1.0 (GitHub Code Scanning)
kscan full-scan /abs/proje --save-baseline    # referans kaydet
kscan full-scan /abs/proje --baseline         # yalniz YENI sorunlar
kscan full-scan /abs/proje --strictness 8     # yalniz guven 8-9
kscan full-scan /abs/proje --base HEAD~1      # diff modu (git)
```

## LLM katmanı (opsiyonel)

Varsayılan **kapalı** — tarama LLM'siz, hızlı ve deterministiktir.

```bash
KSCAN_LLM=1 kscan ask "hata yönetimi nerede?"   # RAG sorusu (OpenAI-uyumlu sunucu)
KSCAN_LLM=1 kscan files "retry mantigi"         # dogal dilde dosya siralamasi
```

Sunucu adresi `LLM_BASE_URL` ile verilir (varsayılan `http://localhost:8080/v1`).

## Ortam değişkenleri

| Değişken | Anlamı | Varsayılan |
|---|---|---|
| `KSCAN_LLM` | `1` ise LLM katmanı açık | kapalı |
| `LLM_BASE_URL` | OpenAI-uyumlu sunucu adresi | `http://localhost:8080/v1` |
| `LLM_MODEL` | sunucudaki model adı | sunucuya göre |
| `EMBEDDER_MODEL` | embedding modeli yolu/adı | yerel BGE-M3 → HF cache |
| `KSCAN_BACKUP_DIR` | `self-perfect` yedek dizini | `/home/gm/_project_backups` |

## Performans (RTX 5090, 28 çekirdek — ölçülmüş)

| İşlem | Süre |
|---|---|
| `index` (339 dosya / 2776 chunk) | 0,7 sn |
| `full-scan` (26 analizör, paralel) | 9-16 sn |
| `full-scan` (kod değişmedi, önbellek) | 0,5 sn |
| `search` (BM25-only) | ~2 sn |

## Kural kitaplığı

Kurallar kod değil **veri**: `data/rules/*.yaml` dosyasına YAML eklemek yeterlidir.

```yaml
- id: "MY-RULE-001"
  severity: "warning"
  type: "regex"
  pattern: "eval\\("
  message: "eval() kullanimi"
```

## Yapı

```
kscan/
├── kscan.py       Giriş: LLM politikası + lib sys.path + chdir
├── lib/           137 modül (cli/ + analizörler) — code-rag-pro v9.1.0 çekirdeği
├── data/          index, BM25, önbellek, kural kitaplığı, raporlar
├── docs/          plan + düzeltme geçmişi + tanıtım sayfası
└── tests/         smoke (9 test) + fixture
```

## Bilinen sınırlar

- Yalnız **Python** hedefler (index kapsamı `*.py`).
- `self-perfect` hedef dosyaları **yeniden yazar** (self-healing); ayrı çalıştırılır.
- `git_intel` yalnız git depolarında; `trend` benchmark geçmişi ister.
- LLM kapalıyken `ask`/`files`/`self-consistency` çalışmaz (dürüst hata verirler).

## Lisans

**MIT** — ücretsiz kullanım, değişiklik ve dağıtım serbest; tek şart **telif satırının
(`Copyright (c) 2026 Selim Keskin`) korunmasıdır**. Ayrıntı: [`LICENSE`](LICENSE).

## Kaynak ve geçmiş

Çekirdek: `_test_only` (code-rag-pro v9.1.0) → `lib/` kuratlı kopya.
Düzeltme geçmişi: `docs/kscan_duzeltme_gecmisi.md`. Plan: `docs/kscan_plani.md`.
