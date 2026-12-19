# kscan — fix history (2026-10-22 → 2026-10-23)

Migrated from the old README (2026-12-19); the current feature documentation lives in
`README.md`.

## LLM-free mode — fix history (2026-10-22)

| Category | Fix |
|----------|-----|
| LLM-free chain (9) | embed error = warning (continue BM25-only); no invalid 4-byte stub when FAISS is missing; `read_index → None` guard; BM25 loads independently of FAISS; early exit checks the BM25 count; **metadata JSON fill** (silent "Total: 0" trap #8); silent `_rebuild_bm25` guard; consecutive `index()` accumulation (trap #9: 4726×2); FAISS-missing notice → debug |
| A1 | `brief`/`--json`: `quick_scan()` was dead code after a `return` inside `briefing()` → moved to a class method |
| A5 | `--skip` (full-scan/quick-scan) wired to `AnalyzerContext(skip=...)`; weights normalized over active analyzers (score stays 0-1); **bonus trap:** quick-scan → `cmd_fullscan(args)` namespace mismatch (`top_n/output/skip` missing → AttributeError) fixed with `getattr` |
| B2 | `self-consistency`: missing argument in `SelfConsistentRefactor(LLMClient())`; `self-perfect`: missing `import ast` |
| C1 | `SONAR_LLM` env switch (`apply_llm_policy()`); default off (now `KSCAN_LLM`) |
| C5 | full-scan/quick-scan index scope `*.py` (consistent with the CLI `index`: 339 files) |
| **B-full (NEW)** | **Real full scan:** `FullScanSuite` (lib/full_scan.py) orchestrates 26 analyzers in 4 phases (project-wide → 5 cross-risk → target-based → LLM). Targets of the target-based phase are taken automatically from the Phase-2 top-N. `full-scan` = full; `--fast` = the legacy 5 |
| **git_intel (NEW)** | `GitAnalytics(self.project_path)`: the repo is searched in the TARGET project, not CWD; GitPython upgraded 3.1.50→3.2.1 (py3.14 circular import fixed); honest "not runnable" outside a git repo |
| **ST graceful fallback (NEW)** | under `SONAR_LLM=1`, the ST 3.14 circular-import `ImportError` killed the scan; `_embed_and_store` now also catches `ImportError` and continues BM25-only (A4 spirit) |
| **xref phase (NEW)** | xref ran in Phase 1 (before top functions existed) → 0 results; moved to Phase 3 (caller map of the top 5 functions) |
| **owasp 0-findings (NEW)** | with no findings owasp said "not runnable" → now an honest "0 findings" (a clean result is not an error) |
| **bug-scan --file (NEW)** | the `--file <path>` value was IGNORED (only used as a bool to pick `scan()`/`summary()`; scanned CWD) → added `BugScanner.scan_file()` + `file_in_metadata()`; chunks of the target file filtered per file; honest error when not indexed (2026-10-23 07:45) |
| **Parallel scan (NEW)** | Phase 1 (10 independent analyzers) + Phase 2 (function × 5 analyzers) via ProcessPool: 1 job per core, dynamic assignment to freed cores (28 cores). **full-scan: 57.8 s → 16.5 s (3.5×)**; results identical (103/103/5362, same top 5). Root-cause analysis: the bottleneck was Phase 2 (48.1/57.8 s = 81%), not Phase 1 (8.9 s) |
| **Result cache (NEW)** | `data/scan_cache.json`: keyed by metadata content hash; unchanged code scans in **0.7 s** (24×); `--no-cache` forces fresh. Side fix: the indexer's `dependencies` list came from an unordered set (nondeterministic metadata) → `sorted(calls)[:20]`; the index is now deterministic (2 runs = same hash) |
| **ST 5.6.1 (NEW)** | sentence-transformers 5.6.0→5.6.1: `losses/angle.py ↔ __init__.py` circular import fixed (py3.14). The local kscan embedder + visor semantic layer came alive. Config: dead path `/home/gm/_ai_models/bge-m3` replaced by an existence check → `BAAI/bge-m3` (local HF cache; verified: 1024-dim vector, retry 0.687 > Scanner 0.655) |
| **E1: SARIF (NEW)** | `full-scan --sarif [PATH]`: SARIF 2.1.0 export (GitHub Code Scanning/CI/IDE standard format; pattern from loomscan). bug_scanner+owasp+standards+legal findings; ruleId `kscan.<rule>` (was `sonar.` before the rename), relative URI (uriBaseId=ROOT) + absolute URI for project-root findings; fixes/cwe/properties.confidence. Verified: 163 results, 23 rules, 0 empty URIs (2026-10-23 09:45) |
| **E2: Baseline (NEW)** | `full-scan --save-baseline [PATH]` (default data/baseline.json) + `--baseline [PATH]`: diff against the previous scan → "X new / Y fixed / Z unchanged" (pattern from detekt/loomscan). Key: (ruleId, uri, line) — a repeated key (same finding in several analyzers) stays sticky; `baseline` section added to the report |
| **E3: Strictness (NEW)** | `full-scan --strictness 1-9` (default 1=all): per-finding confidence (9: error+CWE/CVSS≥9, 8: error, 7: warning+high-risk rule, 5: warning, 3: info, 1: uncertain); only above-threshold findings enter SARIF; `strictness` report section. Verified: 163→92(≥5)→8(≥8)→8(≥9) (2026-10-23 09:50) |
| **E4: Diff mode (NEW)** | `full-scan --base REF`: git diff + untracked .py set → filtered metadata (data/diff_metadata.json) → suite(`meta_path=`) → SARIF filtered to changed files; `diff` report section. Edge cases: non-git = plain error, clean repo = normal scan. Verified: 194 untracked files → 87 of 107 findings in changed files, 0 outside in SARIF (2026-10-23 09:58) |
| **E5: File ranking (NEW)** | `files "question"` (SONAR_LLM=1): natural-language file ranking. Source priority: **daemon :8091** (selimkeskin; already on the GPU — user direction 09:59) → fallback in-process CodeEmbedder (adaptive batch shrink on CUDA OOM). Cache: (model|text) hash → data/embed_cache.npy; first query 20.4 s → later **0.06 s** (340×). Embedding text truncated at 4096 chars (p95 chunk 4.1K). Verified: in the retry query retry_decorator.py ranks 1st (0.451); path display relative to the project root (2026-10-23 10:05) |
| **E6: YAML rule library (NEW)** | rules are data, not code: `data/rules/*.yaml` + `rules --scan <file|dir>` + the `custom_rules` analyzer in full-scan (SARIF/baseline/strictness automatic). Engine: ALL matches (previously first-only), `max_matches`/rule. Cache correctness (3 traps): (a) embedder `batch_size=0` (empty VRAM) → max(1,...); (b) unordered indexer rglob → metadata hash changed between runs → `sorted()` (3 processes = 80ff0ce4 stable); (c) cache pruning via `sorted()` — a new key was mistaken for "oldest" and deleted → insertion order. Verified: 13 rules (5+8 starter), 793 findings/2.0 s (directory), cache cycle hit→rule-change→miss→revert→hit (0.8 s/16 s), smoke 9/9 (2026-10-23 10:35) |

## Measurements (2026-10-22/23)

| Operation | Measurement |
|-----------|-------------|
| `sonar index` | 339 files / 2,776 chunks / **0.7 s** (486 files/s) |
| `sonar search` | ~2.2 s (BM25-only) |
| `sonar bugs` | 103 findings (4e/68w/31i), risk 244, 12 CWE / **4.3 s** |
| `sonar full-scan` (legacy, 5 analyzers) | 20 functions / **1 m 39.8 s** |
| `sonar full-scan` (26 analyzers, **parallel**) | `_rag_system_pro`: **16.5 s** (was 57.8 s — 3.5×); `_test_only` (git repo): **34 s** (was ~120 s); results identical to the serial version |
| `sonar full-scan` (2nd run, code unchanged) | **0.7 s** — cache hit (24×); `--no-cache` forces fresh |
| `SONAR_LLM=1 sonar full-scan` | Phase 4: `ai_interpreter` LLM risk commentary (grade + executive summary + hidden killers) |
| `SONAR_LLM=1 sonar ask` | end-to-end LLM-answered (BM25 → :8080) |

Rule counts per the official README v9.1.0 + AST measurement: BugScanner 33 `_check_*`
(28 active), standards 25, OWASP 10 → 67 core rules (87 including all `_check_*`).
Full-scan inventory (26 analyzers): 19-20 run; git_intel only in git repos;
ai_interpreter/self_consistency require the LLM; self_perfect/resource_analyzer/custom_rule_engine
are out of scope (reasons appear as "not" in the report).

Status as of 2026-10-23 10:35: CLI 59/59 modules import, 57 subcommands; full scan with
26 analyzers + parallel + deterministic cache + SARIF + baseline + strictness + diff +
file ranking + YAML rule library; smoke 9/9; 4-step lint clean.
