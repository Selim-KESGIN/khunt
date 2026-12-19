# Kscan (tool2) — Yapılacaklar Listesi ve Plan

**Oluşturma:** 22 Eki 2026 22:50
**Güncelleme:** 23 Eki 2026 10:35 (SERİ E TAMAM: E1 SARIF + E2 BASELINE + E3 STRICTNESS + E4 DIFF + E5 DOSYA SIRALAMA + E6 YAML KURAL KİTAPLIĞI — hepsi canlı doğrulandı, smoke 9/9, lint temiz. Açık madde KALMADI)
**Durum:** UYGULANIYOR
**Kapsam:** `/home/gm/_krag-v3/tools/kscan/` (code-rag-pro v9.1.0 LLM'siz çekirdek; 57 alt komut, 26 analizör)

---

## 0. Mevcut Durum (22 Eki 2026 23:05 itibarıyla)

- LLM'siz mod (BM25-only) uçtan uca çalışıyor: index → search → bugs → full-scan
- Toplam 10 düzeltme (8 + tuzak #9 birikme + A4 uyarı seviyesi), hepsi canlı doğrulandı
- İlk gerçek index: `_rag_system_pro` — 339 .py dosya / 2.776 chunk (varsayılan `--glob *.py`)
- 14 analizör proje-geneli çalıştırıldı, raporlar `tools/tmp/suite_*.txt` + `tools/tmp/report_rag_pro.json`
- Bellek kayıtları: id=12625 (LLM'siz mod), id=12632 (tarama sonuçları + tuzak #8)
- Doğrulama: 4 adım lint temiz, smoke 4/4
- **Versiyon tespiti (22:58):** `/home/gm/_project_backups/_test_only/` = **20 Eki 2026 eskisi** snapshot (bug_scanner 1.366 satır/31 kural, 193 .py, 20+ dosya farklı). `_test_only` güncel (33 kural, 194 .py, 22 Eki mtime). **Kscan kopyası zaten en yeni versiyon; kayıp yok.**

---

## 1. A — Bilinen Kusurlar (öncelik sırasına göre)

| # | Kusur | Durum | Kanıt / Doğrulama |
|---|-------|-------|-------------------|
| A1 | `brief` çökmesi: `quick_scan()` `briefing()` içinde `return`'dan SONRA tanımlıydı (erişilemez ölü kod) → sınıf metoduna taşındı | **KAPALI 23:00** | `kscan brief` → Health 94.6/100, 150 bug, 37 desen; `--json` → quick_scan çıktısı; lint+smoke temiz |
| A2 | `rules_schema.yaml` yok → "Taranan kural: 0", skor yanıltıcı 100/100(A) | **KAPALI 23:02** | 25 kurallık şema üretildi (`lib/coding_rules/rules_schema.yaml`); canlı: "Taranan kural: 20" (25-5 manuel), Skor 85/100(B), kurallar adıyla basılıyor |
| A3 | `status` BM25 yarıyı göstermiyordu | **KAPALI 23:04** | `BM25: N dokuman` satırı + "vektor kapali, BM25-only" notu; canlı doğrulandı |
| A4 | Her komutta "Index dosyasi bulunamadi" uyarısı | **KAPALI 23:05** | warning → debug; `kscan status` temiz çıktı |
| A5 | `full-scan --skip` tanımlı ama handler'da kullanılmıyor (README §10.6) | **KAPALI 23:25** | `AnalyzerContext(skip=...)` + normalize edilmiş ağırlık; canlı: 5 senaryo (skip/temel/geçersiz-ad/quick-scan/regresyon); bonus tuzak: `quick-scan` → `cmd_fullscan(args)` namespace'te `top_n/output/skip` yoktu → AttributeError (getattr ile düzeltildi); smoke 7→8 test, lint temiz |
| A6 | GitPython 3.1.50 → Python 3.14 circular import (git_intel kapalı) | AÇIK (C3 kararı) | `import git` → ImportError (git.diff) |
| **A7 (YENİ)** | **Index kapsamı tutarsızlığı:** `index` komutu varsayılan `--glob *.py` ile **yalnız .py** indexler (339 dosya/2.776 chunk); `full-scan`/`quick-scan` glob'siz çağrı yapar → **tüm desteklenen uzantılar** indexlenir (651 dosya/4.726 chunk). Aynı proje için iki komut farklı kapsam veriyor | **KAPALI 23:35 (C5(a) ile)** | full-scan + quick-scan `glob_pattern="*.py"`; canlı: karışık dizinde yalnız `a.py` (1 chunk), `b.js` dışarıda — kapsam artık her yerde 339/2.776 |

## 2. B — Doğrulama Eksikleri (e02: test edilmemiş = arızalı)

| # | İş | Kapsam | Durum |
|---|----|--------|-------|
| B1 | Hedef bazlı analizörler LLM'siz canlı test | `xref who_calls/who_imports`, `impact <func>`, `dataflow --file`, `cfg --file`, `trend <func>`, `validate`, `chain`, `refactor <func>` — her biri `_rag_system_pro` üzerinde gerçek hedefle | **KAPALI 23:12** — 10/10 exit=0 + içerik doğrulandı (xref cagiran buldu, impact CRITICAL/242 blast 121 fn, dataflow 3 use-before-def, chain rule tetiklendi); çıktılar `tools/tmp/b1_*.txt` |
| B2 | LLM-bağımlı analizörler | `self-consistency`, `self-perfect`, `interpret`, `enrich`, `ask` — C1 kararı sonrası `KSCAN_LLM=1` ile | **KAPALI 23:40** — `ask` (LLM yanıtlı), `interpret` (60 satır rapor), `enrich` (akış), `self-consistency` (LLMClient wiring düzeltildi; consensus 1.0), `self-perfect` (`import ast` eksik düzeltildi; tam loop dosya yazdığından hedef dizinde koşar) |
| B3 | Smoke test genişletme | Mevcut 4 teste ek: LLM'siz index→search zinciri, metadata-dolum (tuzak #8), birikme (tuzak #9), A1 regresyon | **KAPALI 23:25** — 8/8 test (A5 ile 7→8); fixture `tests/fixture_proj/core.py` eklendi |
| B4 | `ask --no-llm` / BM25-only RAG akışı | `ask` komutu LLM'siz modda uçtan uca | **KAPALI 23:12** — BM25 fallback çalıştı, 155 satır anlamlı çıktı (`tools/tmp/b1_ask_nollm.txt`) |
| **B-full (YENİ)** | **"full-scan" adı gerçek tam tarama olsun (kullanıcı emri 22-10 23:40, B seçeneği)** | `FullScanSuite` (lib/full_scan.py): 4 faz (proje seviyesi 12 → cross-risk 5 → hedef bazlı 6 (hedefler Faz 2 top-N'den OTOMATİK) → LLM 2). Parametre uyumu: hedefsizler doğrudan; owasp bugs çıktısını tüketir; git_intel git deposu yoksa dürüst "calistirilamadi"; self_perfect/resource/custom_rule rapor'da "not". Doğrulama: non-git 19✅+1⚠️+7ℹ️ (59sn); git repo 20✅+0⚠️ (git_intel churn+yazar aktif); LLM modu ai_interpreter çalıştı. Bonus düzeltmeler: git_intel repo yolu (CWD→hedef), ST ImportError zarif düşme, xref Faz 1→3, owasp 0-bulgu dürüst raporu, vektor uyarısı debug'a | **KAPALI 23-10 00:35** — 3 modda canlı; `--fast` eski 5'liyi korur; lint+smoke temiz |
| **B-hız (YENİ)** | **Geciken işleri çok çekirdek + RAM ile hızlandır (kullanıcı emri 23-10 07:07 + onay 08:20: çekirdek başına 1 görev, dinamik atama; önbellek OK; ST yükselt; loomscan Rust kur)** | (1) **Paralel:** Faz 1 (10 bağımsız analizör) + Faz 2 (her fonksiyon = 1 görev) ProcessPoolExecutor, `max_workers=cpu_count()` (28), boşalan çekirdeğe dinamik atama; owasp→bug_scanner bağımlılığı ana süreçte çözüldü (bugs listesi sonuçta taşınır). Ölçüm: **57,8→16,5 sn (3,5x)**, faz2 48,1→10,6 sn, sonuçlar birebir (103/103/5362, top5 aynı). (2) **Önbellek:** `data/scan_cache.json`, anahtar = metadata sha256 + skip; hit = **0,7 sn (24x)**; `--no-cache` zorla taze. Yan bulgu: indexer `dependencies` set→list sırasızdı (nondeterministik metadata) → `sorted()[:20]`, index deterministik. (3) **ST:** 5.6.0→5.6.1 (circular import düştü); visor context exit=0; kscan embedder BGE-M3 yerel cache'ten canlı (1024-dim; sıralama doğru: retry 0,687 > Scanner 0,655); config ölü yol → `BAAI/bge-m3` varlık kontrolü. (4) **loomscan Rust:** `loomscan-regex` py3.14 için PyPI'da YOK → kurulamadı (semgrep motorunda kalır). | **KAPALI 23-10 08:40** — lint 4 adım + smoke 9/9 + 3 hedef canlı (pro/test/cache-hit) |

## 2b. E — Dış Araçtan Borçlanılan Özellikler (kullanıcı onayı 23-10 09:35 "istediğin sıra ile başla")

| # | Özellik (kaynak desen) | Kapsam | Durum |
|---|---|---|---|
| E1 | SARIF 2.1.0 disarısı (`--sarif`; loomscan) | `lib/sarif_export.py`: bug/owasp/standards/legal bulguları → standart SARIF (ruleId `kscan.<kural>`, goreli URI + uriBaseId=ROOT, proje kok bulguda mutlak URI, fixes/cwe/confidence). Doğrulama: 163 sonuc/23 kural/0 bos URI | **KAPALI 23-10 09:45** — lint+canlı |
| E2 | Baseline modu (`--save-baseline`/`--baseline`; loomscan/detekt) | `lib/baseline_diff.py`: (ruleId,uri,satir) anahtariyla diff → "X yeni/Y duzeltildi/Z degisiz"; rapor'a `baseline` bolumu. Not: ayni anahtar birden fazla analizorde gorunurse key dirili kalir (beklenen) | **KAPALI 23-10 09:50** — benzersiz-anahtar testi dogruladi (1 yeni/1 duzeltildi) |
| E3 | Strictness kademeleri (`--strictness 1-9`; loomscan/PHPStan) | `lib/strictness.py`: guven seviyesi haritasi (9: error+CWE/CVSS≥9, 8: error, 7: warning+yuksek-risk, 5: warning, 3: info, 1: belirsiz); esik yalniz SARIF'e uygulanir + rapor `strictness` bolumu. Varsayilan 1 = eski davranis | **KAPALI 23-10 09:55** — 163→92→8→8 daralmasi dogrulandi |
| E4 | Diff/merge-review modu (`--base <ref>`: yalniz degisen dosyalar; loomscan) | `--base REF`: git diff + untracked .py kumesi → filtreli metadata (data/diff_metadata.json) → suite(meta_path=...) → SARIF degisen dosyalara filtrelenir; rapor `diff` bolumu. Kenar durumlar: non-git=duz hata, temiz repo=normal tarama. Dogrulama (23-10 09:58): test repo 194 untracked → 107 bulgunun 87'si degisen dosyada, SARIF'te disinda 0 | **KAPALI 23-10 09:58** — lint+canli |
| E5 | Dogal dilde dosya siralamasi ("bu soruyla ilgili dosyalar?"; visor) | `files "soru"` komutu: BGE-M3 (lib/embedder.py) + code_metadata chunk'lari; vektor orenegi icerik-hash ile data/embed_cache.npy (ilk sorgu maliyet, sonrasi aninda); dosya skoru=max chunk skoru + top-3 tutarlilik. **C1 uyumu:** semantik katman oldugu icin `KSCAN_LLM=1` ister (search --method vector / ask ile ayni desen); varsayilan modda acik hata + kullanim onerisi. **CUDA OOM dayanimi:** ilk canli testte OOM (GPU 29,8/31,4 GiB dolu) → (1) embedding metni 4096 karakterde kesilir (p95 ~4,1K; max 119K karakter), (2) encode_code OOM'da batch'i yariya indirip yeniden dener. **KULLANICI DOGRULTUSU (09:59):** bge-m3 zaten daemon :8091'de aktifken (1,8 GiB) surec ici yenisini yuklemek yanlis → kaynak onceligi: (1) daemon :8091 (selimkeskin; HTTP POST /embed), (2) surec ici CodeEmbedder (fallback). Cache anahtari (model_tag|metin) — model degisince eski vektorlar otomatik gecersiz. Yol gosterimi: proje koku (commonpath) bazli (meta dizininden goreli yol '..' dolugu veriyordu). Dogrulama (10:00-10:05): ilk dolum 20,4 sn (daemon), cache hit **0,06 sn** (340x, 2776/0 ornek); retry sorgusu → retry_decorator.py 1. sirada (0,451, ayirt edici); SQL sorgusunda hedef dosyalar 40./85./336 (croslingual limit, model bagimli — v1 kabul) | **KAPALI 23-10 10:05** — lint+canli+smoke 9/9 |
| E6 | YAML kural kitapligi (kurallar kod degil veri; loomscan 42 pack/2473 kural) | v1 tasarimi (23-10 10:05): (1) motor cift tamir — regex/keyword/ast evaluators TEK degil **tum** eslesmeyi doner + `max_matches`/kural (0=sinirsiz); (2) kitaplik konumu `./data/rules/` → `load_dir()` (deterministik sirali); (3) full-scan Faz-1 paralel gruba gercek `custom_rules` analizoru (placeholder `_note` yerine) → bulgular `bugs` anahtari uzerinden OTOMATIK SARIF+baseline+strictness'e akar; (4) CLI `rules scan` dosya VEYA dizin, `--list` kaynaki gosterir; (5) starter pack (data/rules/starter.yaml — 42-pack deseninin ornegi). **Cache dogruluğu icin 2 kok neden bulundu+duzeltildi (10:20):** (a) embedder adaptif batch: bos VRAM <0,03 GB iken `int(free*32)=0` → `encode(batch_size=0)` ValueError → `max(1, ...)`; (b) indexer `_walk_files` rglob SIRASIZ (scandir sirasi dosya sistemine bagli) → metadata JSON sirasi/hash'i run'lara gore degisip cache hep miss oluyordu → `sorted(_walk_files(...))` (A/B surec-arasi byte-birebir dogrulandi: hash 06b8c064 sabit). Cache anahtarina kural kitapligi hash'i eklendi (kural degisikligi de miss yaptirir); (c) cache pruning sorted() ile calisiyordu — yeni anahtar leksikografik olarak kucukse "en eski" sanilip aninda siliniyordu (cache her daim eski 4 anahtari iceriyordu) → eklenme sirasi (dict/JSON). Dogrulama (10:26-10:35): 3 surec determinism (sorted sonrasi hash sabit); cache dongusu: hit 0,8sn → kural ekle → miss 16,4sn → geri al → hit 0,8sn; STARTER-SON-TEST 349 bulgu (max_matches:2 aktif); smoke 9/9 (1 test E6 uyumlu guncellendi) | **KAPALI 23-10 10:35** — lint+canli+smoke |

## 3. C — Karar Gerektirenler (KARARLAR ALINDI — 22 Eki 23:30, kullanıcı onaylı)

| # | Karar | Karar | Uygulama / Kanıt |
|---|-------|-------|------------------|
| C1 | LLM politikası | **(b) env ile açılabilir** — `KSCAN_LLM=1` açar, varsayılan kapalı | `apply_llm_policy()` (kscan.py); canlı: varsayılan BM25-only, `KSCAN_LLM=1 kscan ask` LLM yanıtlı; smoke `test_llm_politikasi` |
| C2 | Çoklu proje | **(a) `profiles`** (araçta mevcut) | Kod değişikliği yok; README "Kullanım"a eklendi |
| C3 | GitPython/ST 3.14 | **(a) kabul et + dökümante** (yükseltme ayrı iş) | README "Bilinen sınırlamalar" (GitPython + ST maddeleri) |
| C4 | Kurallar envanteri resmi sayfası | Araç Kataloğu (event 28) bellek tablosu | — |
| C5 | Index kapsamı varsayılanı | **(a) her yerde `*.py`** | full-scan + quick-scan `glob_pattern="*.py"`; canlı: karışık dizinde yalnız `a.py` indexlendi (1 chunk), `b.js` dışarıda |

## 4. D — Hijyen ve Düzen

| # | İş | Durum |
|---|----|-------|
| D1 | `tools/kscan/health_report.json` (dashboard çıktısı, araç kökünde) | **KAPALI 23:30** — `data/health_report.json` (karar: taşı) |
| D2 | `tools/tmp/` altında 20+ `suite_*.txt` + log + raporlar | Kanıt olarak tutulacak (onay: tut); yeni çalışmada overwrite |
| D3 | Kscan README güncelleme | **KAPALI 23:45** — LLM'siz mod düzeltme tablosu, kullanım, ölçümler, bilinen sınırlamalar, 9/9 durum |
| D4 | `pyprobe.py.bak.2026-10-22T19:36:06+0300` silme | Event 28 kapanınca (onay bekliyor) |

## 5. Sıra (önerilen akış)

1. **A1 → A2 → A3 → A4** (küçük düzeltmeler; her düzeltmeden sonra: py_compile + smoke + 4 adım lint + canlı doğrulama)
2. **C1 + C2 kararları** (kullanıcı onayı)
3. **B1 + B4** (LLM'siz doğrulama turu; yeni tuzak çıkarsa aynı disiplin: ölç → düzelt → doğrula)
4. **B3** (smoke genişletme)
5. **A5** (analizör seçimi — README yarım kalanını tamamlama)
6. **C3** (GitPython kararı)
7. **D3** (README güncelleme) + bellek kaydı
8. **B2** (LLM-bağımlı analizörler — C1'e bağlı)

## 6. Bitiş Kriterleri (Definition of Done) — 22 Eki 23:45 DOĞRULANDI

- [x] A1-A5 kapatıldı, her biri canlı doğrulandı (A7 C5(a) ile)
- [x] `kscan status` BM25-only durumu doğru gösteriyor
- [x] B1'in 10 komutu da LLM'siz modda gerçek hedefle çalışıyor (B4 `ask --no-llm` dahil)
- [x] Smoke test ≥ 7 test, hepsi geçiyor (**9/9**)
- [x] README "LLM'siz mod" bölümü güncel (D3)
- [x] Tüm bulgular krag-v3'e kayıtlı (f09) — id=12658 (A5), id=12656 (sürüm dersi), 12625/12632
- [x] 4 adım lint temiz (değişen dosyalar)
- [x] B2: LLM-bağımlı 5 komut `KSCAN_LLM=1` ile doğrulandı (2 wiring düzeltmesi)
- [x] C1/C2/C3/C5 karar alındı ve uygulandı

## 7. Yapılmayacaklar (kapsam dışı, kayda)

- `_rag_system_pro` üzerindeki bulguları düzeltmek (o projenin işi; rapor `tools/tmp/`'de)
- vektor/FAISS katmanını LLM'siz modda geliştirmek (BM25 yeterli — karar, checkpoint)
- Araç Kataloğu üretimi (event 28, rafta; kscan satırı oraya yazılır)
- pyprobe değişiklikleri (ayrı plan: `docs/pyprobe_plani.md`)
