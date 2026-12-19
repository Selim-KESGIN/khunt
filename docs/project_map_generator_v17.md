# project_map_generator_v17.py
**Path:** `/home/gm/_rag_system_pro/project_map_generator_v17.py`
**Functions:** 5 | **Classes:** 2
**Chunks:** 45

---

## Imports

- `ast`
- `collections.Counter`
- `collections.defaultdict`
- `datetime.datetime`
- `json`
- `msgpack`
- `multiprocessing.Pool`
- `multiprocessing.cpu_count`
- `multiprocessing.freeze_support`
- `os`
- `pathlib.Path`
- `re`
- `sys`
- `tempfile`
- `typing.Any`
- `typing.Dict`
- `typing.List`
- `typing.Optional`
- `typing.Set`
- `typing.Tuple`
- `typing.Union`

## Functions

### `_is_camel_case_global()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 59–62 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `_parallel_file_worker()`, `_detect_ghost_entities()` |

**Signature:**
```python
def _is_camel_case_global(name: str) -> bool:
```

**Calls:** `isalpha()`, `isupper()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `_parallel_file_worker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 411–477 |
| **Type** | function |
| **Complexity** | 16 ⚠️ |
| **Called by** | `scan_project()` |

**Signature:**
```python
def _parallel_file_worker(args: Tuple[Path, Path]) -> Dict[str, Any]:
```

**Calls:** `read()`, `str()`, `group()`, `open()`, `match()`, `relative_to()`, `startswith()`, `AgentSourceVisitor()`, `list()`, `lower()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `_parse_pyproject_toml()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 480–500 |
| **Type** | function |
| **Complexity** | 12 ⚠️ |

**Signature:**
```python
def _parse_pyproject_toml(content: str) -> Dict[str, Any]:
```

**Calls:** `any()`, `splitlines()`, `partition()`, `lower()`, `split()`, `startswith()`, `append()`, `strip()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `_parse_requirements_txt()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 503–514 |
| **Type** | function |
| **Complexity** | 9 ⚠️ |
| **Called by** | `scan_project()` |

**Signature:**
```python
def _parse_requirements_txt(content: str) -> Dict[str, Any]:
```

**Calls:** `group()`, `splitlines()`, `match()`, `lower()`, `startswith()`, `append()`, `strip()`, `index()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 846–854 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def main() -> None:
```

**Calls:** `save_all()`, `scan_project()`, `resolve()`, `len()`, `freeze_support()`, `print()`, `Path()`, `cwd()`, `AgentProjectAnalyzerV17()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


## Class: `AgentProjectAnalyzerV17`

Enterprise Semantic Sovereign v17.0 - Single-Pass Fusion Engine with Complete Relational DB Deep Extraction.

**Methods:** 18

### `AgentProjectAnalyzerV17.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 520–538 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, project_path: Path, output_dir: Path):
```

**Calls:** `resolve()`, `defaultdict()`, `set()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.is_excluded_path()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 540–541 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def is_excluded_path(self, rel_path: Path) -> bool:
```

**Calls:** `any()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.scan_project()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 543–653 |
| **Type** | method |
| **Complexity** | 32 ⚠️ |
| **Called by** | `main()` |

**Signature:**
```python
def scan_project(self, verbose: bool = False) -> None:
```

**Calls:** `group()`, `get()`, `_parse_requirements_txt()`, `upper()`, `_parallel_file_worker()`, `list()`, `append()`, `Path()`, `str()`, `update()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17._detect_dead_code()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 655–667 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def _detect_dead_code(self) -> Dict[str, Any]:
```

**Calls:** `set()`, `get()`, `items()`, `len()`, `startswith()`, `append()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17._detect_ghost_entities()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 669–678 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def _detect_ghost_entities(self) -> Dict[str, Any]:
```

**Calls:** `isupper()`, `items()`, `set()`, `append()`, `_is_camel_case_global()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_interface_map()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 680–694 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_interface_map(self) -> Dict[str, Any]:
```

**Calls:** `str()`, `get()`, `items()`, `list()`, `generate_type_coverage_report()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_call_tree_map()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 696–701 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_call_tree_map(self) -> Dict[str, Any]:
```

**Calls:** `items()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_api_endpoints_map()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 703–708 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_api_endpoints_map(self) -> Dict[str, Any]:
```

**Calls:** `append()`, `items()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_database_schema_map()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 710–719 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_database_schema_map(self) -> Dict[str, Any]:
```

v17.0 Deep Database Structural Schema mapping tables, fully relational fields, types and sql scripts.

**Calls:** `now()`, `len()`, `isoformat()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_dependency_graph()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 721–741 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_dependency_graph(self) -> Dict[str, Any]:
```

v17.0 Master Dependency Verification Layer mapping all modules cleanly without metadata slips.

**Calls:** `extend()`, `get()`, `pop()`, `items()`, `list()`, `sorted()`, `set()`, `append()`, `add()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_error_handling_map()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 743–747 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_error_handling_map(self) -> Dict[str, Any]:
```

**Calls:** `list()`, `len()`, `items()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_type_coverage_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 749–762 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `generate_interface_map()`, `_compile_master_manifest()` |

**Signature:**
```python
def generate_type_coverage_report(self) -> Dict[str, Any]:
```

**Calls:** `sum()`, `items()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_doc_coverage_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 764–775 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_doc_coverage_report(self) -> Dict[str, Any]:
```

v17.0 Re-fused Absolute Docstring Verification Map with itemized missing locations.

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_code_smells_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 777–778 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_code_smells_report(self) -> Dict[str, Any]:
```

**Calls:** `items()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_async_chains_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 780–781 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_async_chains_report(self) -> Dict[str, Any]:
```

**Calls:** `items()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.generate_import_analysis()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 783–788 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_compile_master_manifest()` |

**Signature:**
```python
def generate_import_analysis(self) -> Dict[str, Any]:
```

**Calls:** `sorted()`, `items()`, `set()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17._compile_master_manifest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 790–805 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `save_all()` |

**Signature:**
```python
def _compile_master_manifest(self) -> Dict[str, Any]:
```

**Calls:** `generate_error_handling_map()`, `generate_code_smells_report()`, `generate_api_endpoints_map()`, `generate_database_schema_map()`, `generate_dependency_graph()`, `_detect_ghost_entities()`, `generate_doc_coverage_report()`, `generate_call_tree_map()`, `generate_import_analysis()`, `generate_type_coverage_report()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentProjectAnalyzerV17.save_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 807–843 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `main()` |

**Signature:**
```python
def save_all(self) -> None:
```

FAIL-SAFE PROTOKOLU: Broadcasts atomic, zero-waste dual package structures (.mpk + .json) flawlessly.

**Calls:** `mkdir()`, `write()`, `str()`, `dump()`, `packb()`, `items()`, `replace()`, `_compile_master_manifest()`, `print()`, `NamedTemporaryFile()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


## Class: `AgentSourceVisitor`

v17.0 Master Unified Single-Pass Visitor: Fully fused relational DB, metadata layers & explicit doc tracking.

**Methods:** 20

### `AgentSourceVisitor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 68–112 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, rel_path: str, is_test: bool):
```

**Calls:** `defaultdict()`, `set()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_Module()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 114–116 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def visit_Module(self, node: ast.Module):
```

**Calls:** `generic_visit()`, `get_docstring()`, `strip()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_Import()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 118–128 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def visit_Import(self, node: ast.Import):
```

**Calls:** `add()`, `generic_visit()`, `append()`, `strip()`, `unparse()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_ImportFrom()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 130–142 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def visit_ImportFrom(self, node: ast.ImportFrom):
```

**Calls:** `add()`, `generic_visit()`, `append()`, `strip()`, `unparse()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_Try()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 144–156 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def visit_Try(self, node: ast.Try):
```

**Calls:** `append()`, `visit()`, `unparse()`, `len()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_ClassDef()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 158–203 |
| **Type** | method |
| **Complexity** | 17 ⚠️ |

**Signature:**
```python
def visit_ClassDef(self, node: ast.ClassDef):
```

**Calls:** `any()`, `add()`, `sum()`, `get_docstring()`, `isinstance()`, `startswith()`, `generic_visit()`, `append()`, `strip()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor._register_func_meta()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 205–289 |
| **Type** | method |
| **Complexity** | 17 ⚠️ |
| **Called by** | `visit_FunctionDef()`, `visit_AsyncFunctionDef()` |

**Signature:**
```python
def _register_func_meta(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef], is_async: bool):
```

**Calls:** `any()`, `add()`, `splitlines()`, `get_docstring()`, `len()`, `generic_visit()`, `append()`, `strip()`, `unparse()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_FunctionDef()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 291–291 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def visit_FunctionDef(self, node: ast.FunctionDef): self._register_func_meta(node, is_async=False)
```

**Calls:** `_register_func_meta()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_AsyncFunctionDef()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 292–292 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef): self._register_func_meta(node, is_async=True)
```

**Calls:** `_register_func_meta()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_Assign()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 294–308 |
| **Type** | method |
| **Complexity** | 7  |

**Signature:**
```python
def visit_Assign(self, node: ast.Assign):
```

**Calls:** `str()`, `any()`, `upper()`, `isinstance()`, `generic_visit()`, `append()`, `add()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_AnnAssign()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 310–329 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def visit_AnnAssign(self, node: ast.AnnAssign):
```

**Calls:** `isinstance()`, `generic_visit()`, `append()`, `add()`, `unparse()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_If()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 331–333 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def visit_If(self, node: ast.If):
```

**Calls:** `generic_visit()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor._track_loop()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 335–341 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `visit_For()`, `visit_While()`, `visit_AsyncFor()` |

**Signature:**
```python
def _track_loop(self, node: ast.AST):
```

**Calls:** `generic_visit()`, `max()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_For()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 343–343 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def visit_For(self, node: ast.For): self._track_loop(node)
```

**Calls:** `_track_loop()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_While()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 344–344 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def visit_While(self, node: ast.While): self._track_loop(node)
```

**Calls:** `_track_loop()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_AsyncFor()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 345–345 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def visit_AsyncFor(self, node: ast.AsyncFor): self._track_loop(node)
```

**Calls:** `_track_loop()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_ExceptHandler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 347–349 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def visit_ExceptHandler(self, node: ast.ExceptHandler):
```

**Calls:** `generic_visit()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_BoolOp()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 351–353 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def visit_BoolOp(self, node: ast.BoolOp):
```

**Calls:** `generic_visit()`, `len()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_Name()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 355–357 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def visit_Name(self, node: ast.Name):
```

**Calls:** `generic_visit()`, `append()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`


### `AgentSourceVisitor.visit_Call()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/project_map_generator_v17.py` |
| **Line** | 359–408 |
| **Type** | method |
| **Complexity** | 31 ⚠️ |

**Signature:**
```python
def visit_Call(self, node: ast.Call):
```

**Calls:** `group()`, `upper()`, `search()`, `isinstance()`, `len()`, `generic_visit()`, `endswith()`, `append()`, `unparse()`

**Imports:** `ast`, `json`, `os`, `re`, `sys`, `tempfile`, `collections.Counter`, `collections.defaultdict`

