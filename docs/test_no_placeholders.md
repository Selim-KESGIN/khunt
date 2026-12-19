# test_no_placeholders.py
**Path:** `/home/gm/_rag_system_pro/tests/test_no_placeholders.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 2

---

## Imports

- `pathlib.Path`
- `re`
- `unittest`

## Class: `TestNoPlaceholders`

Tum kaynak dosyalarda placeholder arama.

**Methods:** 1

### `TestNoPlaceholders.test_no_forbidden_patterns()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_no_placeholders.py` |
| **Line** | 21–53 |
| **Type** | method |
| **Complexity** | 15 ⚠️ |

**Signature:**
```python
def test_no_forbidden_patterns(self):
```

Yasakli pattern'ler (pass, ..., TODO, NotImplementedError) yok.

**Calls:** `str()`, `join()`, `rglob()`, `open()`, `fail()`, `relative_to()`, `items()`, `replace()`, `len()`, `readlines()`

**Imports:** `re`, `unittest`, `pathlib.Path`

