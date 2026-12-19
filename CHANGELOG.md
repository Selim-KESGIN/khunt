# Changelog — kscan

Format: Keep a Changelog · Sürümleme: SemVer

## [2.0.0] — 2026-12-19

### Değişti
- **Ad:** `sonar` → **`kscan`** (proje, klasör, launcher, SARIF kural ön eki `kscan.*`,
  `KSCAN_LLM`); tüm `sonar` izleri kod ve dokümandan temizlendi.
- **Ayrı depo:** `/home/gm/_kscan` — tarihçe `git filter-branch` ile krag-v3'ten
  taşındı (kaybolan commit yok).
- **Lisans:** MIT, © 2026 Selim Keskin.
- README yeniden yazıldı: tanıtım, Specs (62 komut / 26 analizör / 87 kural),
  profiller, `serve`, gizlilik, tuzağalar.
- `requirements.txt` eklendi (17 doğrudan bağımlılık, 3.13 venv sürümleri).
- `docs/index.html` tanıtım sayfası (harici bağımsızlığı yok).

### Düzeltildi
- `--version` bayrağı (`__version__` CLI'ye bağlıydı ama bağlı değildi) → `kscan 2.0.0`.
- Ölü `--config` bayrağı işlevlendirildi: `KEY=DEĞER` env dosyası olarak yüklenir.
- Çıkış kodları: `bugs` yol-argümanı reddi ve `full-scan` olmayan yol → **exit 2**
  (önceden sessiz 0 — CI'yı yanıltırdı).
- `self_perfect` yedek dizini `KSCAN_BACKUP_DIR` ile taşınabilir.

## [1.x] — 2026-10-22 / 10-24 (sonar dönemi, özet)

- Araç evi: code-rag-pro v9.1.0 çekirdeği `lib/`'e kuratlı kopya; LLM politikası C1
  (varsayılan kapalı).
- **full-scan:** 26 analizör, 4 faz, ProcessPool ile paralel — 57,8 sn → 16,5 sn (3,5×).
- **Sonuç önbelleği:** içerik-hash; kod değişmezse 0,7 sn (24×); deterministik index.
- **Seri E:** SARIF 2.1.0 · baseline diff · strictness · diff modu (`--base`) ·
  doğal dilde dosya sıralaması (`files`) · YAML kural kitaplığı (`rules`).
- Ortam: sentence-transformers 5.6.1 (py3.14 circular-import onarısı), GitPython 3.2.1,
  embedder BGE-M3 (yerel HF cache).
- Düzeltmeler: `bug-scan --file` yok sayılıyordu; `xref` Faz 1'de 0 sonuç veriyordu;
  owasp "0 bulgu"yu hata sayıyordu; metadata nondeterminizmi (`sorted`) giderildi.
  Ayrıntı: `docs/kscan_duzeltme_gecmisi.md`.
