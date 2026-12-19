# kscan (tool2) — TODO list and plan

**Created:** 2026-10-22 22:50
**Updated:** 2026-10-23 10:35 (SERIES E DONE: E1 SARIF + E2 BASELINE + E3 STRICTNESS + E4 DIFF + E5 FILE RANKING + E6 YAML RULE LIBRARY — all live-verified, smoke 9/9, lint clean. No open items)
**Status:** APPLIED (historical; all items closed)
**Scope:** `/home/gm/_kscan/` (code-rag-pro v9.1.0 LLM-free core; 57 subcommands at the time, 26 analyzers)

---

## 0. State as of 2026-10-22 23:05

- LLM-free mode (BM25-only) works end to end: index → search → bugs → full-scan
- 10 fixes total (8 + trap #9 accumulation + A4 log level), all live-verified
- First real index: `_rag_system_pro` — 339 .py files / 2,776 chunks (default `--glob *.py`)
- 14 analyzers run project-wide; reports in `tools/tmp/suite_*.txt` + `tools/tmp/report_rag_pro.json`
- Memory records: id=12625 (LLM-free mode), id=12632 (scan results + trap #8)
- Verification: 4-step lint clean, smoke 4/4
- **Version check (22:58):** `/home/gm/_project_backups/_test_only/` is an **Oct 20** snapshot (bug_scanner 1,366 lines/31 rules, 193 .py, 20+ files differ). `_test_only` is current (33 rules, 194 .py, Oct 22 mtime). **The kscan copy is already the newest version; nothing lost.**

---

## 1. A — Known defects (by priority)

| # | Defect | Status | Evidence / verification |
|---|--------|--------|--------------------------|
| A1 | `brief` crash: `quick_scan()` was defined **after** `return` inside `briefing()` (unreachable dead code) → moved to a class method | **CLOSED 23:00** | `kscan brief` → Health 94.6/100, 150 bugs, 37 patterns; `--json` → quick_scan output; lint+smoke clean |
| A2 | `rules_schema.yaml` missing → "rules scanned: 0", misleading score 100/100(A) | **CLOSED 23:02** | 25-rule schema generated (`lib/coding_rules/rules_schema.yaml`); live: "rules scanned: 20" (25-5 manual), score 85/100(B), rules printed by name |
| A3 | `status` did not show the BM25 half | **CLOSED 23:04** | `BM25: N documents` line + "vector off, BM25-only" note; live-verified |
| A4 | "index file not found" warning on every command | **CLOSED 23:05** | warning → debug; `kscan status` clean output |
| A5 | `full-scan --skip` defined but unused in the handler (README §10.6) | **CLOSED 23:25** | `AnalyzerContext(skip=...)` + normalized weights; live: 5 scenarios (skip/basic/bad-name/quick-scan/regression); bonus trap: `quick-scan` → `cmd_fullscan(args)` namespace lacked `top_n/output/skip` → AttributeError (fixed with getattr); smoke 7→8 tests, lint clean |
| A6 | GitPython 3.1.50 → Python 3.14 circular import (git_intel off) | OPEN (decision C3) | `import git` → ImportError (git.diff) |
| **A7 (NEW)** | **Index scope inconsistency:** `index` defaults to `--glob *.py` (**only .py**, 339 files/2,776 chunks) while `full-scan`/`quick-scan` called without a glob → indexed **all supported extensions** (651 files/4,726 chunks). Two commands, two scopes for the same project | **CLOSED 23:35 (via C5(a))** | full-scan + quick-scan use `glob_pattern="*.py"`; live: mixed directory indexes only `a.py` (1 chunk), `b.js` excluded — scope now 339/2,776 everywhere |

## 2. B — Verification gaps (e02: untested = broken)

| # | Task | Scope | Status |
|---|------|-------|--------|
| B1 | Target-based analyzers, live test without LLM | `xref who_calls/who_imports`, `impact <func>`, `dataflow --file`, `cfg --file`, `trend <func>`, `validate`, `chain`, `refactor <func>` — each against a real target in `_rag_system_pro` | **CLOSED 23:12** — 10/10 exit=0 + content verified (xref found callers, impact CRITICAL/242 blast 121 fns, dataflow 3 use-before-def, chain rule fired); outputs in `tools/tmp/b1_*.txt` |
| B2 | LLM-dependent analyzers | `self-consistency`, `self-perfect`, `interpret`, `enrich`, `ask` — with `KSCAN_LLM=1` after decision C1 | **CLOSED 23:40** — `ask` (LLM answer), `interpret` (60-line report), `enrich` (flow), `self-consistency` (LLMClient wiring fixed; consensus 1.0), `self-perfect` (missing `import ast` fixed; full loop writes files so it runs in the target directory) |
| B3 | Extend smoke tests | Added to the existing 4: LLM-free index→search chain, metadata fill (trap #8), accumulation (trap #9), A1 regression | **CLOSED 23:25** — 8/8 tests (7→8 with A5); fixture `tests/fixture_proj/core.py` added |
| B4 | `ask --no-llm` / BM25-only RAG flow | `ask` end-to-end in LLM-free mode | **CLOSED 23:12** — BM25 fallback worked, 155 lines of meaningful output (`tools/tmp/b1_ask_nollm.txt`) |
| **B-full (NEW)** | **Make "full-scan" a real full scan (user order 2026-10-22 23:40, option B)** | `FullScanSuite` (lib/full_scan.py): 4 phases (12 project-wide → 5 cross-risk → 6 target-based, targets taken AUTOMATICALLY from Phase 2 top-N → 2 LLM). Parameter compatibility: targetless ones run directly; owasp consumes bugs output; git_intel honestly reports "not runnable" outside a git repo; self_perfect/resource/custom_rule appear as "not" in the report. Verification: non-git 19✅+1⚠️+7ℹ️ (59 s); git repo 20✅+0⚠️ (git_intel churn+authors active); LLM mode ran ai_interpreter. Bonus fixes: git_intel repo path (CWD→target), graceful ST ImportError fallback, xref moved Phase 1→3, owasp honest 0-finding report, vector warning → debug | **CLOSED 2026-10-23 00:35** — live in 3 modes; `--fast` keeps the legacy 5; lint+smoke clean |
| **B-speed (NEW)** | **Speed up with all cores + RAM (user order 2026-10-23 07:07 + approval 08:20: 1 job per core, dynamic assignment; cache OK; upgrade ST; install loomscan Rust)** | (1) **Parallel:** Phase 1 (10 independent analyzers) + Phase 2 (one job per function) via ProcessPoolExecutor, `max_workers=cpu_count()` (28), dynamic assignment to freed cores; the owasp→bug_scanner dependency resolved in the main process (bug list carried in the result). Measured: **57.8→16.5 s (3.5×)**, phase 2 48.1→10.6 s, results identical (103/103/5362, same top 5). (2) **Cache:** `data/scan_cache.json`, key = metadata sha256 + skip; hit = **0.7 s (24×)**; `--no-cache` forces fresh. Side finding: indexer `dependencies` was an unordered set→list (nondeterministic metadata) → `sorted()[:20]`, index now deterministic. (3) **ST:** 5.6.0→5.6.1 (circular import gone); visor context exit=0; kscan embedder BGE-M3 live from local cache (1024-dim; ranking correct: retry 0.687 > Scanner 0.655); dead config path → `BAAI/bge-m3` with existence check. (4) **loomscan Rust:** `loomscan-regex` NOT on PyPI for py3.14 → could not install (stays on the semgrep engine). | **CLOSED 2026-10-23 08:40** — 4-step lint + smoke 9/9 + 3 live targets (pro/test/cache-hit) |

## 2b. E — Features borrowed from external tools (user approval 2026-10-23 09:35 "start in whatever order")

| # | Feature (source pattern) | Scope | Status |
|---|--------------------------|-------|--------|
| E1 | SARIF 2.1.0 export (`--sarif`; loomscan) | `lib/sarif_export.py`: bug/owasp/standards/legal findings → standard SARIF (ruleId `kscan.<rule>`, relative URI + uriBaseId=ROOT, absolute URI for project-root findings, fixes/cwe/confidence). Verified: 163 results / 23 rules / 0 empty URIs | **CLOSED 2026-10-23 09:45** — lint+live |
| E2 | Baseline mode (`--save-baseline`/`--baseline`; loomscan/detekt) | `lib/baseline_diff.py`: diff keyed by (ruleId,uri,line) → "X new / Y fixed / Z unchanged"; `baseline` section in the report. Note: a key seen in several analyzers stays sticky (expected) | **CLOSED 2026-10-23 09:50** — unique-key test passed (1 new / 1 fixed) |
| E3 | Strictness levels (`--strictness 1-9`; loomscan/PHPStan) | `lib/strictness.py`: confidence map (9: error+CWE/CVSS≥9, 8: error, 7: warning+high-risk, 5: warning, 3: info, 1: uncertain); threshold applied to SARIF only + `strictness` report section. Default 1 = old behavior | **CLOSED 2026-10-23 09:55** — narrowing 163→92→8→8 verified |
| E4 | Diff/merge-review mode (`--base <ref>`: changed files only; loomscan) | `--base REF`: git diff + untracked .py set → filtered metadata (data/diff_metadata.json) → suite(meta_path=...) → SARIF filtered to changed files; `diff` report section. Edge cases: non-git = plain error, clean repo = normal scan. Verified (09:58): test repo 194 untracked → 87 of 107 findings in changed files, 0 outside in SARIF | **CLOSED 2026-10-23 09:58** — lint+live |
| E5 | Natural-language file ranking ("which files relate to this?"; visor) | `files "question"`: BGE-M3 (lib/embedder.py) + code_metadata chunks; vector samples cached by content hash in data/embed_cache.npy (first query costs, later instant); file score = max chunk score + top-3 consistency. **C1 compliance:** as a semantic layer it requires `KSCAN_LLM=1` (same pattern as search --method vector / ask); in default mode it errors honestly with usage advice. **CUDA OOM resilience:** first live test hit OOM (GPU 29.8/31.4 GiB used) → (1) embedding text truncated at 4096 chars (p95 ~4.1K; max 119K chars), (2) encode_code halves the batch and retries on OOM. **USER CORRECTION (09:59):** while bge-m3 is already active as daemon :8091 (1.8 GiB), loading a second in-process copy is wrong → source priority: (1) daemon :8091 (selimkeskin; HTTP POST /embed), (2) in-process CodeEmbedder (fallback). Cache key (model_tag|text) — old vectors auto-invalidate on model change. Path display based on the project root (commonpath); relative paths from the meta dir produced '..' clutter. Verified (10:00-10:05): first fill 20.4 s (daemon), cache hit **0.06 s** (340×, 2776/0 samples); retry query → retry_decorator.py ranked 1st (0.451, discriminative); SQL query ranked targets 40./85./336 (cross-lingual limit, model-dependent — accepted for v1) | **CLOSED 2026-10-23 10:05** — lint+live+smoke 9/9 |
| E6 | YAML rule library (rules are data, not code; loomscan 42 packs/2473 rules) | v1 design (10:05): (1) engine double-fix — regex/keyword/ast evaluators return **all** matches, not just the first + `max_matches` per rule (0=unlimited); (2) library location `./data/rules/` → `load_dir()` (deterministic order); (3) real `custom_rules` analyzer in the full-scan Phase-1 parallel group (replacing the `_note` placeholder) → findings flow AUTOMATICALLY into SARIF+baseline+strictness via the `bugs` key; (4) CLI `rules scan` accepts a file OR directory, `--list` shows the source; (5) starter pack (data/rules/starter.yaml — sample of the 42-pack pattern). **Two root causes of cache correctness found+fixed (10:20):** (a) embedder adaptive batch: with <0.03 GB free VRAM `int(free*32)=0` → `encode(batch_size=0)` ValueError → `max(1, ...)`; (b) indexer `_walk_files` rglob was UNORDERED (scandir order depends on the filesystem) → metadata JSON order/hash varied per run so the cache always missed → `sorted(_walk_files(...))` (cross-process byte-identical A/B verified: hash 06b8c064 stable). Rule-library hash added to the cache key (rule changes also force a miss); (c) cache pruning used sorted() — a new key that was lexicographically smaller was treated as "oldest" and deleted immediately (the cache always kept the old 4 keys) → insertion order (dict/JSON). Verified (10:26-10:35): 3-process determinism (hash stable after sorting); cache cycle: hit 0.8 s → add rule → miss 16.4 s → revert → hit 0.8 s; STARTER-SON-TEST 349 findings (max_matches:2 active); smoke 9/9 (1 test updated for E6) | **CLOSED 2026-10-23 10:35** — lint+live+smoke |

## 3. C — Decisions (TAKEN — 2026-10-22 23:30, user-approved)

| # | Decision | Outcome | Implementation / evidence |
|---|----------|---------|----------------------------|
| C1 | LLM policy | **(b) enable via env** — `KSCAN_LLM=1` turns it on; default off | `apply_llm_policy()` (kscan.py); live: default BM25-only, `KSCAN_LLM=1 kscan ask` answers with the LLM; smoke `test_llm_policy` |
| C2 | Multi-project | **(a) `profiles`** (already in the tool) | No code change; added to README "Usage" |
| C3 | GitPython/ST 3.14 | **(a) accept + document** (upgrade is separate work) | README "Known limitations" (GitPython + ST entries) |
| C4 | Official page of the rules inventory | Tool Catalog (event 28) memory table | — |
| C5 | Default index scope | **(a) `*.py` everywhere** | full-scan + quick-scan `glob_pattern="*.py"`; live: mixed dir indexes only `a.py` (1 chunk), `b.js` excluded |

## 4. D — Hygiene and order

| # | Task | Status |
|---|------|--------|
| D1 | `tools/kscan/health_report.json` (dashboard output at the tool root) | **CLOSED 23:30** — moved to `data/health_report.json` (decision: move) |
| D2 | 20+ `suite_*.txt` + logs + reports under `tools/tmp/` | Kept as evidence (approval: keep); overwritten on new runs |
| D3 | Update the kscan README | **CLOSED 23:45** — LLM-free fix table, usage, measurements, known limitations, 9/9 status |
| D4 | Delete `pyprobe.py.bak.2026-10-22T19:36:06+0300` | When event 28 closes (approval pending) |

## 5. Order (recommended flow)

1. **A1 → A2 → A3 → A4** (small fixes; after each: py_compile + smoke + 4-step lint + live verification)
2. **C1 + C2 decisions** (user approval)
3. **B1 + B4** (LLM-free verification round; if a new trap appears, same discipline: measure → fix → verify)
4. **B3** (smoke extension)
5. **A5** (analyzer selection — finish what the README left open)
6. **C3** (GitPython decision)
7. **D3** (README update) + memory record
8. **B2** (LLM-dependent analyzers — depends on C1)

## 6. Definition of Done — verified 2026-10-22 23:45

- [x] A1-A5 closed, each live-verified (A7 via C5(a))
- [x] `kscan status` shows BM25-only state correctly
- [x] All 10 B1 commands work with real targets in LLM-free mode (incl. B4 `ask --no-llm`)
- [x] Smoke tests ≥ 7, all passing (**9/9**)
- [x] README "LLM-free mode" section current (D3)
- [x] All findings recorded in krag-v3 (f09) — id=12658 (A5), id=12656 (version lesson), 12625/12632
- [x] 4-step lint clean (changed files)
- [x] B2: the 5 LLM-dependent commands verified with `KSCAN_LLM=1` (2 wiring fixes)
- [x] C1/C2/C3/C5 decided and implemented

## 7. Out of scope (recorded)

- Fixing findings in `_rag_system_pro` (that project's job; report lives in `tools/tmp/`)
- Extending the vector/FAISS layer in LLM-free mode (BM25 is enough — decision, checkpoint)
- Tool Catalog production (event 28, on the shelf; the kscan row goes there)
- pyprobe changes (separate plan: `docs/pyprobe_plani.md`)
