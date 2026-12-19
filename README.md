# kscan — LLM'siz kod istihbarati tool'u

**Kaynak:** `_test_only` (code-rag-pro v9.1.0) → `lib/` (kuratlı kopya, 131 .py)
**Rol:** pyprobe (el feneri: hızlı nokta sorgusu) → **kscan (derin tarama: index + analiz)**
**LLM politikası (C1):** Varsayılan **kapalı** (`LLM_DISABLED=1`); `KSCAN_LLM=1` ile
LLM katmanı açılır (`:8080`). Semantik katman = asistan.

## Kullanım

```bash
kscan --help                     # 56 alt komut
kscan rules --list               # kurallar
kscan rules --scan /abs/dosya.py # kod kural taraması
kscan bugs /abs/proje            # bug taraması
kscan index /abs/proje           # index kur (varsayılan kapsam: *.py — C5)
kscan search "hybrid search"     # BM25 arama (index gerektirir)
kscan full-scan /abs/proje       # GERÇEK tam tarama: 26 analizorün tamamı
kscan full-scan /abs/proje --fast   # hızlı mod: yalnız 5 cross-risk analizör
kscan full-scan /abs/proje --skip bug_scanner,git_intel
kscan full-scan /abs/proje --sarif      # SARIF 2.1.0 disari (CI/IDE)
kscan full-scan /abs/proje --save-baseline   # referans kaydet
kscan full-scan /abs/proje --baseline        # sadece YENI sorunlari vurgula
kscan full-scan /abs/proje --strictness 8    # yalniz guven 8-9 bulgular
kscan full-scan /abs/proje --base HEAD~1     # diff modu: yalniz degisen .py (git repo)
KSCAN_LLM=1 kscan files "retry mantigi"      # dogal dilde dosya siralamasi (daemon :8091)
kscan rules --list                     # kural kitapligi (built-in + data/rules/)
kscan rules --scan /abs/dizin          # ozel kural taramasi (dosya veya dizin)
kscan status                     # sistem durumu
# Kural ekleme = data/rules/ klasorune YAML dosyasi (kod degisikligi yok):
#   - id: "MY-RULE-001"
#     severity: "warning"
#     type: "regex"
#     pattern: "eval\\("
#     message: "eval() kullanimi"
KSCAN_LLM=1 kscan ask "..."      # LLM katmanı açık RAG sorusu
KSCAN_LLM=1 kscan self-consistency <fonksiyon>
```

- Hedef yollar **mutlak** verilir (c11); `./data/` varsayılanları `tools/kscan/data/`'a çözülür.
- Launcher: `~/.local/bin/kscan` → venv python (`/home/gm/_python_venv`).
- Çoklu proje: `profiles` komutu (C2 kararı — proje başına adlandırılmış index).

## LLM'siz mod — düzeltme geçmişi (22-10-2026)

| Kategori | Düzeltme |
|---|---|
| LLM'siz zincir (9) | embed hatası = uyarı (BM25-only devam); FAISS yoksa 4 baytlık geçersiz stub yazılmaz; `read_index → None` koruması; BM25 FAISS'ten bağımsız yüklenir; erken-çıkış BM25 sayısını kontrol eder; **metadata JSON dolumu** (sessiz "Total: 0" tuzak #8); `_rebuild_bm25` sessiz koruması; art arda `index()` biriktirmesi (tuzak #9: 4726×2); FAISS-yok uyarısı → debug |
| A1 | `brief`/`--json`: `quick_scan()` `briefing()` içinde `return`'dan sonra ölü koddu → sınıf metoduna taşındı |
| A5 | `--skip` (full-scan/quick-scan) `AnalyzerContext(skip=...)`'e bağlandı; ağırlıklar aktif analizörler üzerine normalize (skor 0-1'de); **bonus tuzak:** quick-scan → `cmd_fullscan(args)` namespace uyumsuzluğu (`top_n/output/skip` yoktu → AttributeError) `getattr` ile çözüldü |
| B2 | `self-consistency`: `SelfConsistentRefactor(LLMClient())` eksik argüman; `self-perfect`: eksik `import ast` |
| C1 | `KSCAN_LLM` env açıcısı (`apply_llm_policy()`); varsayılan kapalı |
| C5 | full-scan/quick-scan index kapsamı `*.py` (CLI `index` ile tutarlı: 339 dosya) |
| **B-full (YENİ)** | **Gerçek tam tarama:** `FullScanSuite` (lib/full_scan.py) 26 analizörü 4 fazda orkestralar (proje seviyesi → cross-risk 5 → hedef bazlı → LLM). Hedef bazlıların hedefi Faz 2 top-N'den otomatik. `full-scan` = tam; `--fast` = eski 5'li. |
| **git_intel (YENİ)** | `GitAnalytics(self.project_path)`: repo CWD'de değil HEDEF projede aranır; gitPython 3.1.50→3.2.1 yükseltildi (3.14 circular import düştü); git deposu olmayan projede dürüst "calistirilamadi" |
| **ST zarif düşme (YENİ)** | `KSCAN_LLM=1`'de ST 3.14 circular import `ImportError` fırlatıyordu → tarama ölüyordu; `_embed_and_store` `ImportError`'ı da yakalar, BM25-only devam (A4 ruhu) |
| **xref faz (YENİ)** | xref, Faz 1'de (top fonksiyon belinmeden) koşuyordu → 0 sonuç; Faz 3'e taşındı (top 5 fonksiyonun cagiran haritasi) |
| **owasp 0-bulgu (YENİ)** | bulgu yoksa owasp "calistirilamadi" diyordu → artık dürüst "0 bulgu" (temiz sonuç, hata değil) |
| **bug-scan --file (YENİ)** | `--file <yol>` değeri YOKSAYLIYORDU (sadece bool olarak `scan()`/`summary()` seçimi yapıyordu; CWD taraması) → `BugScanner.scan_file()` + `file_in_metadata()` eklendi; hedef dosya chunk'ları dosya bazında filtrelenir; indexte yoksa dürüst hata (23-10 07:45) |
| **Paralel tarama (YENİ)** | Faz 1 (10 bağımsız analizör) + Faz 2 (fonksiyon×5 analizör) ProcessPool ile paralel: çekirdek başına 1 görev, boşalan çekirdeğe dinamik atama (28 çekirdek). **full-scan: 57,8 sn → 16,5 sn (3,5x)**; sonuçlar birebir aynı (103/103/5362, top5 aynı). Kök neden analizi: darboğaz Faz 2'ydi (48,1 sn/57,8 = %81), Faz 1 değil (8,9 sn) |
| **Sonuç önbelleği (YENİ)** | `data/scan_cache.json`: metadata içerik hash'i anahtar; kod değişmedikce tarama **0,7 sn** (24x). `--no-cache` ile zorla taze. Yan düzeltme: indexer'ın `dependencies` listesi set'ten sırasız geliyordu (metadata nondeterministikti) → `sorted(calls)[:20]`; index artık deterministik (2 çalıştırma = aynı hash) |
| **ST 5.6.1 (YENİ)** | sentence-transformers 5.6.0→5.6.1: `losses/angle.py ↔ __init__.py` circular import düştü (py3.14). Kscan yerel embedder + visor semantik katmanı canlandı. Config: ölü yol `/home/gm/_ai_models/bge-m3` yerine varlık kontrolü → `BAAI/bge-m3` (yerel HF cache; doğrulama: 1024-dim vektör, retry 0,687 > Scanner 0,655) |
| **E1: SARIF (YENİ)** | `full-scan --sarif [YOL]`: SARIF 2.1.0 disarısı (GitHub Code Scanning/CI/IDE standart formatı; loomscan deseninden). bug_scanner+owasp+standards+legal bulguları; ruleId `kscan.<kural>`, goreli URI (uriBaseId=ROOT) + proje kok bulgularda mutlak URI; fixes/cwe/properties.confidence. Doğrulama: 163 sonuc, 23 kural, 0 bos URI (23-10 09:45) |
| **E2: Baseline (YENİ)** | `full-scan --save-baseline [YOL]` (vars. data/baseline.json) + `--baseline [YOL]`: onceki taramayla diff → "X yeni / Y duzeltildi / Z degisiz" (detekt/loomscan deseninden). Anahtar: (ruleId, uri, satir) — tekrar eden anahtarda (ayni bulgu birden fazla analizorde) key dirili kalir; rapor'a `baseline` bolumu girer |
| **E3: Strictness (YENİ)** | `full-scan --strictness 1-9` (vars. 1=hepsi): bulguya guven seviyesi (9: error+CWE/CVSS≥9, 8: error, 7: warning+yuksek-risk kurali, 5: warning, 3: info, 1: belirsiz); esik ustu yalniz SARIF'e girer, rapor'a `strictness` bolumu. Doğrulama: 163→92(≥5)→8(≥8)→8(≥9) (23-10 09:50) |
| **E4: Diff modu (YENİ)** | `full-scan --base REF`: git diff + untracked .py kumesi → filtreli metadata (data/diff_metadata.json) → suite(`meta_path=`) → SARIF degisen dosyalara filtrelenir; rapor'a `diff` bolumu. Kenar durumlar: non-git = duz hata, temiz repo = normal tarama + bilgi. Doğrulama: 194 untracked dosya → 107 bulgunun 87'si degisen dosyada, SARIF disinda 0 (23-10 09:58) |
| **E5: Dosya siralamasi (YENİ)** | `files "soru"` (KSCAN_LLM=1): dogal dilde dosya siralamasi. Kaynak onceligi: **daemon :8091** (selimkeskin; zaten GPU'da — kullanici dogrultusu 09:59) → fallback surec-ici CodeEmbedder (CUDA OOM'da adaptif batch daraltilir). Cache: (model\|metin) hash → data/embed_cache.npy; ilk sorgu 20,4 sn → sonraki **0,06 sn** (340x). Embedding metni 4096K'da kesilir (p95 chunk 4,1K). Doğrulama: retry sorgusunda retry_decorator.py 1. sirada (0,451); yol gosterimi proje koku bazli (23-10 10:05) |
| **E6: YAML kural kitapligi (YENİ)** | Kurallar kod degil veri: `data/rules/*.yaml` + `rules --scan <dosya\|dizin>` + full-scan `custom_rules` analizoru (SARIF/baseline/strictness otomatik). Motor: TUM eslesme (eski: yalniz ilk), `max_matches`/kural. Cache dogruluğu (3 tuzak): (a) embedder `batch_size=0` (bos VRAM) → max(1,...); (b) indexer rglob SIRASIZ → metadata hash'i run'lara gore degisti → `sorted()` (3 surec = 80ff0ce4 sabit); (c) cache pruning `sorted()` ile — yeni anahtar "en eski" sanilip siliniyordu → eklenme sirasi. Doğrulama: 13 kural (5+8 starter), 793 bulgu/2,0 sn (dizin), cache dongusu hit→kural degisimi→miss→geri→hit (0,8sn/16sn), smoke 9/9 (23-10 10:35) |

## Ölçümler (22-23 Eki 2026)

| İşlem | Ölçüm |
|---|---|
| `kscan index` | 339 dosya / 2.776 chunk / **0,7 sn** (486 dosya/sn) |
| `kscan search` | ~2,2 sn (BM25-only) |
| `kscan bugs` | 103 bulgu (4e/68w/31i), risk 244, 12 CWE / **4,3 sn** |
| `kscan full-scan` (eski, 5 analizör) | 20 fonksiyon / **1m39.8sn** |
| `kscan full-scan` (26 analizör, **paralel**) | `_rag_system_pro`: **16,5 sn** (eski: 57,8 sn — 3,5x); `_test_only` (git repo): **34 sn** (eski: ~120 sn); sonuçlar seri sürümle birebir |
| `kscan full-scan` (kod değişmeden **2. tarama**) | **0,7 sn** — önbellek hit'i (24x); `--no-cache` = zorla taze |
| `KSCAN_LLM=1 kscan full-scan` | Faz 4: `ai_interpreter` LLM risk yorumu çalışır (grade + executive summary + hidden killers) |
| `KSCAN_LLM=1 kscan ask` | uçtan uca LLM yanıtlı (BM25 → :8080) |

Resmi kural sayıları (README v9.1.0 + AST ölçümü): BugScanner 33 `_check_*` (28 aktif),
standards 25, OWASP 10 → ana kurallar toplamı 67 (tam `_check_*` dahil 87).
Tam tarama envanteri (26 analizör): 19-20'su koşar; git_intel yalnız git deposunda;
ai_interpreter/self_consistency LLM açıkta; self_perfect/resource_analyzer/custom_rule_engine
kapsam dışı (nedenleriyle raporda "not" olarak).

## Yapı

```
kscan/
├── kscan.py      Giriş: apply_llm_policy() (C1) + lib sys.path + chdir
├── lib/          _test_only kaynak kopyası (cli/ + 130 kök modul)
│   └── coding_rules/rules_schema.yaml  (A2: 25 kural şeması)
├── data/         index + metadata + BM25 kalıcı dosyaları
└── tests/
    ├── test_smoke.py   (e02) 9 test: başlangıç, LLM-off, tuzak #8/#9, A1, A5, C1, BM25 zinciri
    └── fixture_proj/   smoke fixture (core.py)
```

Hariç (kasıtlı): `build/`, proje `tests/`, `*.bak`, `egg-info`, doküman dizinleri.

## Bilinen sınırlamalar

- **sentence-transformers: ÇÖZÜLDÜ** (5.6.0 → 5.6.1, 23-10 08:35) — `losses/angle.py ↔
  __init__.py` circular import düştü; yerel embedder (BGE-M3, yerel HF cache) ve visor
  semantik katmanı canlı. `KSCAN_LLM=1` LLM client'ini (:8080) + vektor dolumunu açar
  (varsayılan mod BM25-only, hızlı).
- **GitPython: ÇÖZÜLDÜ** (3.1.50 → 3.2.1, 23-10 00:30) — 3.14 circular import düştü,
  `import git` temiz, git_intel git depolu projelerde aktif (canlı doğrulandı).
- **loomscan Rust tier (bilgi):** `loomscan-regex`'in py3.14 için PyPI wheel'i yok →
  loomscan semgrep/python motorunda kalır; tam taramada taint katmanı 21+ dk (tuzak),
  derin taramada kscan tercih (16 sn / 0,7 sn cache).
- `self-perfect` proje dosyalarını yeniden yazar (self-healing loop) — hedef dizinde çalıştırın.
- `trend`: benchmark geçmişi gerektirir; boş geçmişte dürüst "0 veri noktası" verir.

## Durum (23-10-2026 10:35)

- CLI: 59/59 modul import, 57 alt komut; **tam tarama 26 analizör + PARALEL + ÖNBELLEK (deterministik) + SARIF + BASELINE + STRICTNESS + DIFF + DOSYA SIRALAMA + YAML KURAL KİTAPLIĞI**
- **Hız:** full-scan 57,8 sn → **16,5 sn** (3,5x, 28 çekirdek); kod değişmeden **0,8 sn** (önbellek — şimdi yapısal olarak garantili); `files` ilk sorgu 20,4 sn → cache **0,06 sn** (340x)
- Smoke: **9/9** test (pytest), 4 adım lint temiz (isort/ruff/black/mypy)
- **Ortam:** ana iş ortamı `/home/gm/_python_313_venv` (3.13.14 sabit, uv kilitli); launcher'lar göç etti (23-10 09:10)
- Doğrulanmış: 14 analizör + 10 hedef bazlı + `ask` (2 mod) + tam tarama (seri/paralel/git/LLM) + GitPython 3.2.1 + **ST 5.6.1 (embedder + visor canlı)** + **SERİ E TAMAM: E1 SARIF, E2 baseline, E3 strictness, E4 diff, E5 dosya sıralama, E6 YAML kural kitaplığı**
- **Modül davranış denetimi TAMAM (23-10 07:45):** 57 komut tek tek, timeout'lu; 1 gerçek hata bulundu+düzeltildi (`bug-scan --file`); `serve`/`watch`/`repl` bloklayıcı (beklenen); `watch .` CWD'yi re-index'leyip `data/`'daki proje indeksini ezer (davranış tuzağı)
- Plan: `/home/gm/_krag-v3/docs/kscan_plani.md` (A1-A5, B1-B4, B-full, hızlandırma kapalı; C1/C2/C3/C5 kararlı)
- `_test_only` resmi geliştirme konumudur; kscan/ = kuratlı tool evi
