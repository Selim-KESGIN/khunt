# ocr_cleaner.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `logging`
- `re`

## Class: `OCRCleaner`

OCR hata duzeltme motoru.

**Methods:** 6

### `OCRCleaner.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py` |
| **Line** | 13–44 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `logging`, `re`


### `OCRCleaner.fix_garbled_chars()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py` |
| **Line** | 46–51 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `clean()`, `test_fix_garbled_chars()` |

**Signature:**
```python
def fix_garbled_chars(self, text: str) -> str:
```

Garbled Turkce karakterleri duzelt.

**Calls:** `items()`, `replace()`

**Imports:** `logging`, `re`


### `OCRCleaner.normalize_whitespace()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py` |
| **Line** | 53–58 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `clean()`, `test_normalize_whitespace()` |

**Signature:**
```python
def normalize_whitespace(self, text: str) -> str:
```

Whitespace anomalilerini normalize et.

**Calls:** `strip()`, `sub()`

**Imports:** `logging`, `re`


### `OCRCleaner.fix_hyphenation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py` |
| **Line** | 60–62 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `clean()`, `test_fix_hyphenation()` |

**Signature:**
```python
def fix_hyphenation(self, text: str) -> str:
```

Satir sonu hecelemesini kaldir.

**Calls:** `sub()`

**Imports:** `logging`, `re`


### `OCRCleaner.spell_correct()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py` |
| **Line** | 64–74 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `clean()` |

**Signature:**
```python
def spell_correct(self, text: str) -> str:
```

Basit sozluk bazli spell correction.

**Calls:** `group()`, `isupper()`, `lower()`, `capitalize()`, `sub()`

**Imports:** `logging`, `re`


### `OCRCleaner.clean()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/ocr_cleaner.py` |
| **Line** | 76–86 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `process()`, `test_clean_full_pipeline()`, `test_clean_raises_on_none()` |

**Signature:**
```python
def clean(self, text: str) -> str:
```

Tam OCR temizlik pipelinei.

**Calls:** `ValueError()`, `fix_garbled_chars()`, `spell_correct()`, `len()`, `normalize_whitespace()`, `fix_hyphenation()`, `strip()`

**Imports:** `logging`, `re`

