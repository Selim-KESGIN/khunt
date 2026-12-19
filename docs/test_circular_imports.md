# test_circular_imports.py
**Path:** `/home/gm/_rag_system_pro/tests/test_circular_imports.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `ast`
- `os`
- `pathlib.Path`
- `unittest`

## Class: `TestNoCircularImports`

AST-level: proje modullerinde circular import yok.

**Methods:** 3

### `TestNoCircularImports.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circular_imports.py` |
| **Line** | 19–40 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `read()`, `str()`, `rglob()`, `open()`, `walk()`, `relative_to()`, `replace()`, `isinstance()`, `split()`, `append()`

**Imports:** `ast`, `os`, `unittest`, `pathlib.Path`


### `TestNoCircularImports.test_no_cycles()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circular_imports.py` |
| **Line** | 42–74 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |

**Signature:**
```python
def test_no_cycles(self):
```

60 dosyada circular import dongusu yok.

**Calls:** `dfs()`, `get()`, `join()`, `fail()`, `pop()`, `tuple()`, `keys()`, `list()`, `len()`, `sorted()`

**Imports:** `ast`, `os`, `unittest`, `pathlib.Path`


### `TestNoCircularImports.test_all_modules_parsed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circular_imports.py` |
| **Line** | 76–81 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_all_modules_parsed(self):
```

En az 50 modul basariyla parse edilmis.

**Calls:** `len()`, `assertGreaterEqual()`

**Imports:** `ast`, `os`, `unittest`, `pathlib.Path`

