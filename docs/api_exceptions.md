# api_exceptions.py
**Path:** `/home/gm/_rag_system_pro/api/api_exceptions.py`
**Functions:** 1 | **Classes:** 8
**Chunks:** 17

---

## Imports

- `fastapi.HTTPException`
- `fastapi.Request`
- `fastapi.responses.JSONResponse`
- `logging`

## Functions

### `setup_exception_handlers()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 144–235 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def setup_exception_handlers(app: "FastAPI") -> None:
```

FastAPI uygulamasina exception handler'lari kaydet.

Bu fonksiyon api.py'de app olusturulduktan sonra cagrilmalidir.

Args:
    app: FastAPI uygulama instance'i.

Side Effects:
    - app.exception_handler dekoratorlerini ekler.
    - Yakalanmayan exception'lar icin generic handler ekler.

**Calls:** `exception_handler()`, `__import__()`, `str()`, `type()`, `error()`, `JSONResponse()`, `isoformat()`, `utcnow()`, `warning()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `APIError`

API hata baz sinifi.

Tum ozellestirilmis exception'lar bu siniftan turer.
Guvenli hata mesaji + log detayi ayrimi saglar.

Args:
    status_code: HTTP status kodu.
    detail: Kullanici dostu hata mesaji.
    log_detail: Log icin teknik detay (opsiyonel).
    headers: Ek HTTP header'lar.

Security:
    detail: Kullanici dostu, PII icermez.
    log_detail: Teknik detay, loglara yazilir.

**Methods:** 1

### `APIError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 44–52 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `ClarificationNeeded`

Kullanici sorgusu belirsiz veya cok kisa (400).

**Methods:** 1

### `ClarificationNeeded.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 113–120 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `ConflictError`

Cakisma hatasi (409).

**Methods:** 1

### `ConflictError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 80–85 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `DatabaseError`

Veritabani hatasi (500).

**Methods:** 1

### `DatabaseError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 91–96 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `NotFoundError`

Kaynak bulunamadi hatasi (404).

**Methods:** 1

### `NotFoundError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 58–63 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `PipelineError`

Pipeline isleme hatasi (500).

**Methods:** 1

### `PipelineError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 102–107 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `RateLimitError`

Rate limit asildi hatasi (429).

**Methods:** 1

### `RateLimitError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 126–137 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `str()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`


## Class: `ValidationError`

Validasyon hatasi (422).

**Methods:** 1

### `ValidationError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_exceptions.py` |
| **Line** | 69–74 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `fastapi.HTTPException`, `fastapi.Request`, `fastapi.responses.JSONResponse`

