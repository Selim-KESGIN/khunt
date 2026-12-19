# validate_code.py
**Path:** `/home/gm/_rag_system_pro/scripts/validate_code.py`
**Functions:** 13 | **Classes:** 1
**Chunks:** 14

---

## Imports

- `argparse`
- `ast`
- `os`
- `pathlib.Path`
- `re`
- `subprocess`
- `sys`

## Functions

### `ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 68–69 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `run_validation()` |

**Signature:**
```python
def ok(msg: str) -> None:
```

**Calls:** `print()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `warn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 72–73 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `run_validation()` |

**Signature:**
```python
def warn(msg: str) -> None:
```

**Calls:** `print()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `fail()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 76–77 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_admin_state_class()`, `test_ollama_provider()`, `test_openai_provider()`, `test_anthropic_provider()`, `test_streaming_method()`, `test_generate_rag_method()`, `test_rag_chain_class()`, `test_run_method()` |

**Signature:**
```python
def fail(msg: str) -> None:
```

**Calls:** `print()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `info()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 80–81 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `get_filtered_doc_ids()`, `_check_qdrant()`, `__init__()`, `__init__()`, `enable_hot_reload()`, `cancel()`, `_init_components()`, `_close_components()` |

**Signature:**
```python
def info(msg: str) -> None:
```

**Calls:** `print()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_ast_parse()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 88–98 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_ast_parse(file_path: Path) -> tuple[bool, str | None]:
```

Dosyanin syntax hatasi icermedigini dogrula.

**Calls:** `open()`, `type()`, `read()`, `parse()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_circular_imports()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 105–171 |
| **Type** | function |
| **Complexity** | 21 ⚠️ |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_circular_imports(root_dir: Path) -> list[tuple[str, str]]:
```

Tum Python dosyalarinda import dongusu tespiti.

**Calls:** `get()`, `remove()`, `open()`, `split()`, `append()`, `with_suffix()`, `dfs()`, `str()`, `set()`, `exists()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_type_hints()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 178–219 |
| **Type** | function |
| **Complexity** | 19 ⚠️ |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_type_hints(file_path: Path, strict: bool = False) -> list[str]:
```

Public fonksiyon/class/metodlarda type hint eksikligini tespit et.

**Calls:** `read()`, `open()`, `walk()`, `startswith()`, `isinstance()`, `set()`, `append()`, `parse()`, `add()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_placeholders()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 226–252 |
| **Type** | function |
| **Complexity** | 8 ⚠️ |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_placeholders(file_path: Path) -> list[str]:
```

pass, ..., NotImplementedError, TODO tespiti.

**Calls:** `open()`, `readlines()`, `startswith()`, `search()`, `enumerate()`, `append()`, `strip()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_docstrings()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 259–286 |
| **Type** | function |
| **Complexity** | 12 ⚠️ |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_docstrings(file_path: Path) -> list[str]:
```

Public API'lerde docstring varligini kontrol et.

**Calls:** `read()`, `open()`, `walk()`, `get_docstring()`, `isinstance()`, `len()`, `startswith()`, `append()`, `parse()`, `strip()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_method_signatures()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 293–325 |
| **Type** | function |
| **Complexity** | 11 ⚠️ |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_method_signatures(root_dir: Path) -> list[str]:
```

Ayni islevin farkli dosyalarda farkli isimlerle cagrildigi durumlari tespit et.

**Calls:** `read()`, `str()`, `any()`, `rglob()`, `open()`, `walk()`, `items()`, `isinstance()`, `setdefault()`, `startswith()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `check_config_attributes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 332–384 |
| **Type** | function |
| **Complexity** | 20 ⚠️ |
| **Called by** | `run_validation()` |

**Signature:**
```python
def check_config_attributes(root_dir: Path) -> list[str]:
```

Config'den okunan attribute'larin gercekten varligini dogrula.

**Calls:** `read()`, `any()`, `rglob()`, `findall()`, `exists()`, `walk()`, `open()`, `isinstance()`, `split()`, `set()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `run_validation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 391–529 |
| **Type** | function |
| **Complexity** | 28 ⚠️ |
| **Called by** | `main()` |

**Signature:**
```python
def run_validation(root_dir: Path, strict: bool = False, fix: bool = False) -> int:
```

Runs all checks on the code. Returns the exit code.

Args:
    root_dir (Path): The root directory to start the validation from.
    strict (bool, optional): Whether to run in strict mode. Defaults to False.
    fix (bool, optional): Whether to fix issues automatically. Defaults to False.

Returns:
    int: The exit code (0 for success, 1 for failure).

**Calls:** `check_config_attributes()`, `any()`, `info()`, `check_type_hints()`, `rglob()`, `check_method_signatures()`, `fail()`, `check_placeholders()`, `warn()`, `len()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/validate_code.py` |
| **Line** | 536–550 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def main() -> int:
```

**Calls:** `add_argument()`, `str()`, `run()`, `resolve()`, `parse_args()`, `print()`, `Path()`, `ArgumentParser()`, `run_validation()`

**Imports:** `argparse`, `ast`, `os`, `re`, `sys`, `pathlib.Path`, `subprocess`


## Class: `Colors`

**Methods:** 0
