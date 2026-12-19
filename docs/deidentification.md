# deidentification.py
**Path:** `/home/gm/_rag_system_pro/preprocessing/deidentification.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `hashlib`
- `logging`
- `re`
- `typing.Any`

## Class: `Deidentifier`

Anonimlestirme motoru.

**Methods:** 7

### `Deidentifier.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 15–40 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `compile()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`


### `Deidentifier._hash()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 42–44 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_mask_person()` |

**Signature:**
```python
def _hash(self, value: str) -> str:
```

Degerin SHA-256 hashini uret.

**Calls:** `encode()`, `sha256()`, `hexdigest()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`


### `Deidentifier._mask_person()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 46–60 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `deidentify()` |

**Signature:**
```python
def _mask_person(self, text: str) -> str:
```

Kisi isimlerini maskele.

**Calls:** `group()`, `finditer()`, `end()`, `reversed()`, `upper()`, `start()`, `list()`, `_hash()`, `strip()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`


### `Deidentifier._mask_ids()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 62–67 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `deidentify()` |

**Signature:**
```python
def _mask_ids(self, text: str) -> str:
```

Kimlik numaralarini maskele.

**Calls:** `sub()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`


### `Deidentifier._mask_phones()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 69–74 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `deidentify()` |

**Signature:**
```python
def _mask_phones(self, text: str) -> str:
```

Telefon numaralarini maskele.

**Calls:** `sub()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`


### `Deidentifier._mask_addresses()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 76–81 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `deidentify()` |

**Signature:**
```python
def _mask_addresses(self, text: str) -> str:
```

Adres bilgilerini maskele.

**Calls:** `sub()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`


### `Deidentifier.deidentify()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/preprocessing/deidentification.py` |
| **Line** | 83–104 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `process()`, `test_mask_person()`, `test_mask_tckn()`, `test_mask_phone()`, `test_returns_mapping()` |

**Signature:**
```python
def deidentify(self, text: str) -> dict[str, Any]:
```

Tam anonimlestirme pipelinei.

**Calls:** `ValueError()`, `_mask_addresses()`, `_mask_ids()`, `clear()`, `len()`, `_mask_person()`, `_mask_phones()`, `dict()`

**Imports:** `hashlib`, `logging`, `re`, `typing.Any`

