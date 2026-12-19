# khunt — code intelligence without an LLM

🇬🇧 English · 🇹🇷 [Türkçe](README.tr.md)

**PyPI:** https://pypi.org/project/khunt/ · **GitHub:** https://github.com/Selim-KESGIN/khunt · **Issues:** https://github.com/Selim-KESGIN/khunt/issues

**Intro.** Code-quality tools usually come in one of two flavors: either LLM-free and
shallow (pattern matching), or LLM-powered but expensive, slow, and different on every
run. khunt separates the two: 26 deterministic analyzers work on the AST and data flow
— **same code, same findings** — and the large language model joins only when you ask,
behind a single flag (`KHUNT_LLM=1`), for semantic work. A 339-file project is indexed
in 0.7 seconds; when the code is unchanged, a full 26-analyzer scan takes **0.5
seconds**. Feed SARIF 2.1.0 to CI; see only new findings against a baseline.

## Installation

```bash
# Python 3.13 (this machine: /home/gm/_python_313_venv, uv-locked)
/home/gm/_python_313_venv/bin/pip install -r requirements.txt

# Launcher (PATH):
#   ~/.local/bin/khunt -> /home/gm/_khunt/khunt_cli.py
```

## Quick start

```bash
khunt index /abs/project          # BM25 + FAISS index (339 files ~0.7 s)
khunt bugs                        # bug summary (whole project)
khunt bugs function_name          # bugs of a single function
khunt full-scan /abs/project      # 26 analyzers, parallel (~9-16 s)
khunt search "retry logic"        # BM25 search (requires an index)
khunt rules --list                # rule library
khunt status                      # system status
khunt --version                   # version
khunt --help                      # 62 commands
```

Target paths are given as **absolute** paths. Data lives under `/home/gm/_khunt/data/`.

## Specs

### Commands — 62, each documented in `--help`

| Category | Commands |
|---|---|
| **Index & search** | `index` `stats` `search` `files` `status` `history` `projects` `profiles` |
| **Scanning & quality** | `bugs` `bug-scan` `lint` `owasp` `standards` `rules` `validate` `analyze` `full-scan` `quick-scan` |
| **Graph & impact** | `graph` `arch` `architect` `depgraph` `xref` `impact` `dataflow` `cfg` `clones` `patterns` `insights` `smart-risk` `predict` `perf` `feature` `trend` `benchmark` |
| **Reports & docs** | `report` `brief` `docs` `autodoc` `pdf-report` `pro-report` `dashboard` `resource` |
| **RAG & LLM** | `ask` `interpret` `review` `refactor` `self-consistency` `self-perfect` `advisor` `enrich` `prompts` `chain` `domain` `like` |
| **Git & backup** | `git` `backup` |
| **Interfaces** | `serve` (REST API) `watch` `repl` |
| **Other** | `legal` `testgen` |

### Full-scan analyzers (`full-scan`, 26)

Phase 1 (project-wide, parallel): `bug_scanner` · `owasp_scanner` · `standards_checker`
· `custom_rules` · `clone_detector` · `patterns` · `architect` · `depgraph`
· `insights` · `legal_analyzer` · `git_intel` · `feature_analyzer` · `benchmark`/`trend`
Phase 2 (cross-risk, parallel): 5 analyzers × top-N functions → risk ranking
Phase 3 (target-based): `dataflow` · `cfg_analyzer` · `xref` · `impact` · `testgen` · `smart_risk`
Phase 4 (with LLM on): `ai_interpreter` · `self_consistency`

### Rule inventory

| Rule source | Count |
|---|---|
| BugScanner `_check_*` | 33 (28 active), 12+ CWE |
| Standards | 25 |
| OWASP Top 10 | 10 classes |
| Custom YAML rules (`data/rules/`) | 15 starter, unlimited extension |
| **Total** | **87** |

### Output formats

Console (color, `rich`) · `--json` · **SARIF 2.1.0** (`--sarif`) · PDF (`pdf-report`)
· pro-report (HTML) · baseline diff (`--baseline`) · machine-friendly exit codes
(0 clean / 1 error / 2 invalid input).

## CI / IDE integration

```bash
khunt full-scan /abs/project --sarif            # SARIF 2.1.0 (GitHub Code Scanning)
khunt full-scan /abs/project --save-baseline    # store a reference
khunt full-scan /abs/project --baseline         # only NEW findings
khunt full-scan /abs/project --strictness 8     # confidence threshold (below)
khunt full-scan /abs/project --base HEAD~1      # diff mode (git)
```

`--strictness` levels: **9** error+CWE/CVSS≥9 · **8** error · **7** warning+high-risk
rule · **5** warning · **3** info · **1** uncertain (default: everything).

## LLM layer (optional) and privacy

Off by **default** — scanning is LLM-free, fast and deterministic; **your data never
leaves the machine**. When enabled, only semantic commands (`ask`/`files`) send
requests to `LLM_BASE_URL`.

```bash
KHUNT_LLM=1 khunt ask "where is error handling?"   # RAG question
KHUNT_LLM=1 khunt files "retry logic"              # natural-language file ranking
```

## Multi-project (profiles)

Each project lives in its own named index; indexes never overwrite each other:

```bash
khunt profiles create project-a /abs/project-a
khunt profiles switch project-a
khunt --profile project-a index /abs/project-a
khunt profiles delete project-a
khunt projects                    # registered projects
```

## serve — REST API

```bash
khunt serve                       # 127.0.0.1:8001 (change with --host/--port)
```

Authentication: `CODE_RAG_API_KEY` environment variable (or `?api_key=`);
**the default key is `code-rag-pro-dev-key` — change it in production.**

## Environment variables

| Variable | Meaning | Default |
|---|---|---|
| `KHUNT_LLM` | `1` enables the LLM layer | off |
| `LLM_BASE_URL` | OpenAI-compatible server URL | `http://localhost:8080/v1` |
| `LLM_MODEL` | model name on the server | server-dependent |
| `EMBEDDER_MODEL` | embedding model path/name | local BGE-M3 → HF cache |
| `KHUNT_BACKUP_DIR` | `self-perfect` backup directory | `/home/gm/_project_backups` |
| `CODE_RAG_API_KEY` | `serve` API key | `code-rag-pro-dev-key` |

## Global flags

`--profile NAME` (select profile) · `--config FILE` (loads a `KEY=VALUE` env file) ·
`--verbose/-v` · `--quiet/-q` · `--version`

## Performance (RTX 5090, 28 cores — measured)

| Operation | Time |
|---|---|
| `index` (339 files / 2776 chunks) | 0.7 s |
| `full-scan` (26 analyzers, parallel) | 9-16 s |
| `full-scan` (code unchanged, cache hit) | 0.5 s |
| `search` (BM25-only) | ~2 s |

## Rule library

Rules are data, not code: `data/rules/*.yaml` is enough.

```yaml
- id: "MY-RULE-001"
  severity: "warning"
  type: "regex"
  pattern: "eval\\("
  message: "eval() usage"
```

## Traps and troubleshooting

- **`watch .` caution:** it re-indexes CWD and **overwrites the active project index**
  in `data/`. Prefer `--profile` over `watch`.
- **Blocking commands:** `serve`, `watch`, `repl` never return; run them in a separate
  terminal.
- **Stale lock:** if a crash leaves `data/*.lock` behind, delete it (the index rebuilds
  in 0.7 s).
- **Data cleanup:** everything under `data/` is generated — safe to delete and rebuild
  with `index`; except `data/rules/` and `data/profiles/`.
- **Without FAISS** khunt warns and continues BM25-only (search still works).
- **With the LLM off**, `ask`/`files`/`self-consistency` fail honestly.

## Development

```bash
python -m pytest tests/ -q     # 75 tests (smoke + 62-command CLI catalog)
# lint chain: isort -> ruff --fix -> black -> mypy
```

## Known limitations

- Targets **Python** only (index scope `*.py`).
- **Python 3.13** verified; 3.14 untested.
- `self-perfect` **rewrites** target files; run it separately.
- `git_intel` only in git repositories; `trend` requires benchmark history.
- Linux/macOS (launcher is bash; Windows not supported).

## License

**MIT** — free to use, modify and distribute; the only condition is keeping the
**copyright line (`Copyright (c) 2026 Selim Keskin`)**. Details:
[`LICENSE`](LICENSE).

## Source and history

Core: `_test_only` (code-rag-pro v9.1.0) → curated copy in `lib/`.
Changelog: [`CHANGELOG.md`](CHANGELOG.md) · Fix history:
`docs/khunt_fix_history.md` · Plan: `docs/khunt_plani.md` · Landing page:
`docs/index.html`.
