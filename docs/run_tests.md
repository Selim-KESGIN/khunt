# run_tests.py
**Path:** `/home/gm/_rag_system_pro/scripts/run_tests.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `argparse`
- `pathlib.Path`
- `pytest`
- `subprocess`
- `sys`
- `time`
- `watchfiles`

## Functions

### `check_pytest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/run_tests.py` |
| **Line** | 35–45 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `main()` |

**Signature:**
```python
def check_pytest() -> bool:
```

pytest'in yuklu olup olmadigini kontrol et.

Returns:
    bool: True ise pytest yuklu.

**Imports:** `argparse`, `subprocess`, `sys`, `time`, `pathlib.Path`, `pytest`, `watchfiles`


### `run_tests()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/run_tests.py` |
| **Line** | 48–107 |
| **Type** | function |
| **Complexity** | 5  |
| **Called by** | `watch_mode()`, `main()` |

**Signature:**
```python
def run_tests(
```

Test suite'ini calistir.

Args:
    coverage: Coverage raporu uret.
    verbose: Detayli cikti.
    fail_under: Minimum coverage yuzdesi.
    test_path: Test dizini.
    marker: Sadece belirli test marker'i.

Returns:
    int: 0 basarili, 1 basarisiz.

**Calls:** `extend()`, `strftime()`, `join()`, `run()`, `time()`, `print()`, `append()`, `Path()`

**Imports:** `argparse`, `subprocess`, `sys`, `time`, `pathlib.Path`, `pytest`, `watchfiles`


### `watch_mode()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/run_tests.py` |
| **Line** | 110–151 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `main()` |

**Signature:**
```python
def watch_mode(
```

Watch mod: dosya degisikliginde otomatik calistir.

Args:
    coverage: Coverage raporu uret.
    fail_under: Minimum coverage yuzdesi.

**Calls:** `exit()`, `str()`, `watch()`, `run_on_change()`, `run_tests()`, `print()`, `DefaultFilter()`, `Path()`

**Imports:** `argparse`, `subprocess`, `sys`, `time`, `pathlib.Path`, `pytest`, `watchfiles`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scripts/run_tests.py` |
| **Line** | 154–209 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def main() -> None:
```

Ana giris noktasi.

**Calls:** `add_argument()`, `exit()`, `run_tests()`, `parse_args()`, `check_pytest()`, `print()`, `ArgumentParser()`, `watch_mode()`

**Imports:** `argparse`, `subprocess`, `sys`, `time`, `pathlib.Path`, `pytest`, `watchfiles`

