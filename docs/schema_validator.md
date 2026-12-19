# schema_validator.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/schema_validator.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `logging`
- `re`
- `typing.Any`

## Class: `SchemaValidator`

Schema validasyon ve quality gate motoru.

**Methods:** 5

### `SchemaValidator.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/schema_validator.py` |
| **Line** | 14–26 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `compile()`

**Imports:** `logging`, `re`, `typing.Any`


### `SchemaValidator._check_required_fields()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/schema_validator.py` |
| **Line** | 28–36 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `validate()` |

**Signature:**
```python
def _check_required_fields(self, document: dict[str, Any]) -> list[str]:
```

Zorunlu alanlari kontrol et.

**Calls:** `isinstance()`, `append()`, `len()`, `strip()`

**Imports:** `logging`, `re`, `typing.Any`


### `SchemaValidator._check_length()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/schema_validator.py` |
| **Line** | 38–46 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `validate()` |

**Signature:**
```python
def _check_length(self, text: str) -> list[str]:
```

Metin uzunlugunu kontrol et.

**Calls:** `len()`, `append()`

**Imports:** `logging`, `re`, `typing.Any`


### `SchemaValidator._check_encoding()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/schema_validator.py` |
| **Line** | 48–57 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `validate()` |

**Signature:**
```python
def _check_encoding(self, text: str) -> list[str]:
```

Bozuk karakter ve encoding hatalarini kontrol et.

**Calls:** `search()`, `append()`

**Imports:** `logging`, `re`, `typing.Any`


### `SchemaValidator.validate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/schema_validator.py` |
| **Line** | 59–81 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `process()`, `test_valid_document()`, `test_missing_field()`, `test_too_short()` |

**Signature:**
```python
def validate(self, document: dict[str, Any]) -> dict[str, Any]:
```

Dokumani validate et.

**Calls:** `extend()`, `ValueError()`, `get()`, `_check_required_fields()`, `isinstance()`, `len()`, `_check_length()`, `_check_encoding()`, `append()`, `warning()`

**Imports:** `logging`, `re`, `typing.Any`

