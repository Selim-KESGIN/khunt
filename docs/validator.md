# validator.py
**Path:** `/home/gm/_rag_system_pro/feedback/validator.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `hashlib`
- `logging`
- `re`
- `time`
- `typing.Any`

## Class: `FeedbackValidator`

**Methods:** 5

### `FeedbackValidator.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/validator.py` |
| **Line** | 16–20 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, rate_limit_per_min: int = 10) -> None:
```

**Imports:** `hashlib`, `logging`, `re`, `time`, `typing.Any`


### `FeedbackValidator._clean_old_records()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/validator.py` |
| **Line** | 22–27 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_spam()` |

**Signature:**
```python
def _clean_old_records(self, tracker: dict[str, list], current_time: float, window: float = 60.0) -> None:
```

Belirtilen zaman penceresinden eski kayitlari temizler.

**Calls:** `keys()`, `list()`

**Imports:** `hashlib`, `logging`, `re`, `time`, `typing.Any`


### `FeedbackValidator._check_spam()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/validator.py` |
| **Line** | 29–46 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `validate_and_sanitize()` |

**Signature:**
```python
def _check_spam(self, ip_address: str, query_hash: str) -> bool:
```

Rate limit ve duplicate check yapar. Spam ise True doner.

**Calls:** `time()`, `_clean_old_records()`, `len()`, `setdefault()`, `append()`

**Imports:** `hashlib`, `logging`, `re`, `time`, `typing.Any`


### `FeedbackValidator._mask_pii()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/validator.py` |
| **Line** | 48–59 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `validate_and_sanitize()` |

**Signature:**
```python
def _mask_pii(self, text: str) -> str:
```

Basit PII (Email, Telefon, TC Kimlik vb.) maskelemesi.

**Calls:** `sub()`

**Imports:** `hashlib`, `logging`, `re`, `time`, `typing.Any`


### `FeedbackValidator.validate_and_sanitize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/validator.py` |
| **Line** | 61–95 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `test_query_length()`, `test_pii_masking()`, `test_spam_filter()`, `test_hash_spam()`, `receive_feedback()` |

**Signature:**
```python
def validate_and_sanitize(self, data: dict[str, Any], ip_address: str = "") -> tuple[bool, dict[str, Any]]:
```

Gelen veriyi dogrular, maskeler ve spam kontrolu yapar.

Returns:
    Tuple[bool, Dict]: (is_valid, sanitized_data). is_valid False ise is_spam=True yapilabilir.

**Calls:** `sha256()`, `get()`, `_check_spam()`, `encode()`, `hexdigest()`, `len()`, `_mask_pii()`, `warning()`

**Imports:** `hashlib`, `logging`, `re`, `time`, `typing.Any`

