# Changelog — kscan

Format: Keep a Changelog · Versioning: SemVer

## [2.0.0] — 2026-12-19

### Changed
- **Name:** `sonar` → **`kscan`** (project, folder, launcher, SARIF rule-ID prefix
  `kscan.*`, `KSCAN_LLM`); every `sonar` trace removed from code and docs.
- **Standalone repository:** `/home/gm/_kscan` — history carried over from krag-v3 via
  `git filter-branch` (no commit lost).
- **License:** MIT, © 2026 Selim Keskin.
- README rewritten: intro, Specs (62 commands / 26 analyzers / 87 rules), profiles,
  `serve`, privacy, traps. English is primary; Turkish kept in `README.tr.md`.
- `requirements.txt` added (17 direct dependencies, 3.13 venv versions).
- `docs/index.html` landing page (no external dependencies).

### Fixed
- `--version` flag (`__version__` existed but was not wired to the CLI) → `kscan 2.0.0`.
- Dead `--config` flag made functional: loads a `KEY=VALUE` env file.
- Exit codes: `bugs` rejects a path argument and `full-scan` rejects a missing path →
  **exit 2** (previously a silent 0 — misleading for CI).
- `self_perfect` backup directory made portable via `KSCAN_BACKUP_DIR`.

## [1.x] — 2026-10-22 / 10-24 (sonar era, summary)

- Tool home: code-rag-pro v9.1.0 core copied into `lib/`; LLM policy C1 (off by default).
- **full-scan:** 26 analyzers, 4 phases, parallel via ProcessPool — 57.8 s → 16.5 s (3.5×).
- **Result cache:** content-hash keyed; 0.7 s when code unchanged (24×); deterministic index.
- **Series E:** SARIF 2.1.0 · baseline diff · strictness · diff mode (`--base`) ·
  natural-language file ranking (`files`) · YAML rule library (`rules`).
- Environment: sentence-transformers 5.6.1 (py3.14 circular-import fix), GitPython 3.2.1,
  embedder BGE-M3 (local HF cache).
- Fixes: `bug-scan --file` value was ignored; `xref` ran in Phase 1 and returned 0
  results; owasp reported "0 findings" as a failure; metadata nondeterminism resolved
  via `sorted`. Details: `docs/kscan_duzeltme_gecmisi.md`.
