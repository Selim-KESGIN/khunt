# legal_parser.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/legal_parser.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `logging`
- `re`
- `typing.Any`

## Class: `LegalParser`

Hukuki yapi parse motoru.

**Methods:** 3

### `LegalParser.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_parser.py` |
| **Line** | 14–24 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `compile()`

**Imports:** `logging`, `re`, `typing.Any`


### `LegalParser.detect_sections()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_parser.py` |
| **Line** | 26–65 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `process()`, `get_section_types()`, `test_detect_sections_basic()`, `test_detect_sections_no_anchors()` |

**Signature:**
```python
def detect_sections(self, text: str) -> list[dict[str, Any]]:
```

Metni yapisal bolumlere ayir.

**Calls:** `group()`, `ValueError()`, `finditer()`, `end()`, `start()`, `len()`, `enumerate()`, `append()`, `strip()`, `sort()`

**Imports:** `logging`, `re`, `typing.Any`


### `LegalParser.get_section_types()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_parser.py` |
| **Line** | 67–70 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_get_section_types()` |

**Signature:**
```python
def get_section_types(self, text: str) -> list[str]:
```

Metindeki section_type listesini dondur.

**Calls:** `detect_sections()`

**Imports:** `logging`, `re`, `typing.Any`

