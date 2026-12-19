# format_normalizer.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `logging`
- `re`

## Class: `FormatNormalizer`

Format normalizasyon motoru.

**Methods:** 8

### `FormatNormalizer.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 13–29 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `compile()`

**Imports:** `logging`, `re`


### `FormatNormalizer._strip_html()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 31–41 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `normalize()` |

**Signature:**
```python
def _strip_html(self, text: str) -> str:
```

Basit HTML etiket temizligi.

**Calls:** `replace()`, `sub()`

**Imports:** `logging`, `re`


### `FormatNormalizer._extract_footnotes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 43–53 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `normalize()` |

**Signature:**
```python
def _extract_footnotes(self, text: str) -> tuple[str, list[str]]:
```

Dipnotlari ayir.

**Calls:** `join()`, `splitlines()`, `match()`, `append()`, `strip()`

**Imports:** `logging`, `re`


### `FormatNormalizer._extract_signatures()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 55–64 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `normalize()` |

**Signature:**
```python
def _extract_signatures(self, text: str) -> tuple[str, list[str]]:
```

Imza bloklarini ayir.

**Calls:** `finditer()`, `start()`, `list()`, `append()`, `strip()`

**Imports:** `logging`, `re`


### `FormatNormalizer._remove_page_numbers()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 66–73 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `normalize()` |

**Signature:**
```python
def _remove_page_numbers(self, text: str) -> str:
```

Sayfa numaralarini kaldir.

**Calls:** `join()`, `splitlines()`, `match()`, `append()`, `strip()`

**Imports:** `logging`, `re`


### `FormatNormalizer._remove_headers_footers()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 75–82 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `normalize()` |

**Signature:**
```python
def _remove_headers_footers(self, text: str) -> str:
```

Header/footer satirlarini kaldir.

**Calls:** `join()`, `splitlines()`, `match()`, `append()`, `strip()`

**Imports:** `logging`, `re`


### `FormatNormalizer.normalize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 84–106 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_calculate_similarity()`, `process()`, `test_plain_normalize()`, `test_html_strip()`, `test_markdown_heading()`, `test_invalid_format_raises()`, `test_expand_madde_reference()`, `test_expand_synonym()` |

**Signature:**
```python
def normalize(self, text: str, source_format: str = 'plain') -> dict[str, str]:
```

Metni unified Markdown formatina normalize et.

**Calls:** `_to_markdown()`, `_strip_html()`, `ValueError()`, `_extract_signatures()`, `_remove_headers_footers()`, `_extract_footnotes()`, `_remove_page_numbers()`

**Imports:** `logging`, `re`


### `FormatNormalizer._to_markdown()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/format_normalizer.py` |
| **Line** | 108–118 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `normalize()` |

**Signature:**
```python
def _to_markdown(self, text: str) -> str:
```

Basit Markdown iyilestirmeleri.

**Calls:** `join()`, `splitlines()`, `match()`, `append()`, `strip()`

**Imports:** `logging`, `re`

