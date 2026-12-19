# legal_term_normalizer.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/legal_term_normalizer.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `logging`
- `re`

## Class: `LegalTermNormalizer`

Hukuki terim normalizasyon motoru.

**Methods:** 4

### `LegalTermNormalizer.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_term_normalizer.py` |
| **Line** | 13–28 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `logging`, `re`


### `LegalTermNormalizer.normalize_references()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_term_normalizer.py` |
| **Line** | 30–49 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `normalize()` |

**Signature:**
```python
def normalize_references(self, text: str) -> str:
```

Hukuki referanslari normallestir.

**Calls:** `group()`, `join()`, `compile()`, `append()`, `strip()`, `sub()`

**Imports:** `logging`, `re`


### `LegalTermNormalizer.normalize_terms()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_term_normalizer.py` |
| **Line** | 51–57 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `normalize()` |

**Signature:**
```python
def normalize_terms(self, text: str) -> str:
```

Kisaltmalari standart formlara cevir.

**Calls:** `escape()`, `compile()`, `items()`, `sub()`

**Imports:** `logging`, `re`


### `LegalTermNormalizer.normalize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/legal_term_normalizer.py` |
| **Line** | 59–65 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_calculate_similarity()`, `process()`, `test_plain_normalize()`, `test_html_strip()`, `test_markdown_heading()`, `test_invalid_format_raises()`, `test_expand_madde_reference()`, `test_expand_synonym()` |

**Signature:**
```python
def normalize(self, text: str) -> str:
```

Tam normalizasyon pipelinei.

**Calls:** `normalize_references()`, `normalize_terms()`, `ValueError()`

**Imports:** `logging`, `re`

