# api_middleware.py
**Path:** `/home/gm/_rag_system_pro/api/api_middleware.py`
**Functions:** 5 | **Classes:** 2
**Chunks:** 12

---

## Imports

- `fastapi.FastAPI`
- `fastapi.Request`
- `fastapi.Response`
- `fastapi.middleware.cors.CORSMiddleware`
- `logging`
- `observability.tracing.setup_tracing`
- `opentelemetry.instrumentation.fastapi.FastAPIInstrumentor`
- `starlette.middleware.base.BaseHTTPMiddleware`
- `time`
- `uuid`

## Functions

### `setup_cors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 32–52 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `setup_middleware()` |

**Signature:**
```python
def setup_cors(app: FastAPI) -> None:
```

CORS middleware'i yapilandir.

    Gelistirme ortaminda tum origin'lere izin verir.
    Production'da spesifik origin'ler sinirlanmalidir.

    Args:
        app: FastAPI uygulama instance'i.

    Security:
        Production'da allow_origins=["https://yourdomain.com"]
seklinde sinirlanmalidir.

**Calls:** `info()`, `add_middleware()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `setup_request_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 104–111 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `setup_middleware()` |

**Signature:**
```python
def setup_request_id(app: FastAPI) -> None:
```

Request ID middleware'i ekle.

Args:
    app: FastAPI uygulama instance'i.

**Calls:** `info()`, `add_middleware()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `setup_logging()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 230–237 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()`, `setup_middleware()` |

**Signature:**
```python
def setup_logging(app: FastAPI) -> None:
```

Logging middleware'i ekle.

Args:
    app: FastAPI uygulama instance'i.

**Calls:** `info()`, `add_middleware()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `setup_tracing_middleware()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 244–254 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `setup_middleware()` |

**Signature:**
```python
def setup_tracing_middleware(app: FastAPI) -> None:
```

OpenTelemetry tracing middleware'ini ekle.

**Calls:** `instrument_app()`, `info()`, `setup_tracing()`, `warning()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `setup_middleware()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 256–275 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def setup_middleware(app: FastAPI) -> None:
```

Tum middleware'leri uygulamaya ekle.

Siralama onemlidir (en son eklenen ilk calisir):
    1. OpenTelemetry (en ust katman)
    2. Request ID 
    3. Logging
    4. CORS (en alt katman)

Args:
    app: FastAPI uygulama instance'i.

Side Effects:
    app.middleware'leri ekler.

**Calls:** `setup_logging()`, `setup_tracing_middleware()`, `setup_cors()`, `setup_request_id()`, `info()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


## Class: `LoggingMiddleware`

HTTP istek/yanit loglama middleware'i.

Her istegin method, path, IP, status code ve sure bilgilerini
loglar. Hata durumlarinda ek detay loglanir.

Attributes:
    logger: logging.Logger instance'i.

Security:
    - PII (kullanici adi, e-posta) loglanmaz.
    - Sorgu parametreleri max 200 karakterle sinirlidir.
    - IP adresi son okteti maskelenir (ornegin: 192.168.1.xxx).

**Methods:** 4

### `LoggingMiddleware.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 133–135 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, app, logger: logging.Logger | None = None) -> None:
```

**Calls:** `getLogger()`, `super()`, `__init__()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `LoggingMiddleware._mask_ip()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 138–151 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `dispatch()` |

**Signature:**
```python
def _mask_ip(ip: str) -> str:
```

IP adresinin son oktetini maskele.

Args:
    ip: IP adresi (ornegin: 192.168.1.100).

Returns:
    str: Maskelenmis IP (ornegin: 192.168.1.xxx).

**Calls:** `len()`, `join()`, `split()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `LoggingMiddleware._truncate_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 154–166 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `dispatch()` |

**Signature:**
```python
def _truncate_query(query: str, max_len: int = 200) -> str:
```

Sorgu string'ini kisalt.

Args:
    query: Sorgu string'i.
    max_len: Maksimum uzunluk.

Returns:
    str: Kisaltilmis sorgu.

**Calls:** `len()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


### `LoggingMiddleware.dispatch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 168–227 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
async def dispatch(self, request: Request, call_next: callable) -> Response:
```

Istegi logla, yaniti al, sonucu logla.

Args:
    request: Gelen HTTP istegi.
    call_next: Sonraki middleware/handler.

Returns:
    Response: Yanit.

**Calls:** `type()`, `_mask_ip()`, `get()`, `error()`, `getattr()`, `time()`, `decode()`, `_truncate_query()`, `body()`, `log()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`


## Class: `RequestIDMiddleware`

Her HTTP istege benzersiz ID atayan middleware.

X-Request-ID header'i yoksa yeni UUID uretir.
Yanit header'ina X-Request-ID ekler.

Attributes:
    header_name: Request ID header adi.

Thread-Safety:
    Stateless; thread-safe.

Security:
    Request ID kullanici girdisi icermez; sadece izlenebilirlik icindir.

**Methods:** 1

### `RequestIDMiddleware.dispatch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_middleware.py` |
| **Line** | 77–101 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
async def dispatch(self, request: Request, call_next: callable) -> Response:
```

Istek/yanit zincirinde request ID ekle.

Args:
    request: Gelen HTTP istegi.
    call_next: Sonraki middleware/handler.

Returns:
    Response: X-Request-ID header'i eklenmis yanit.

**Calls:** `str()`, `uuid4()`, `get()`, `call_next()`

**Imports:** `logging`, `time`, `uuid`, `fastapi.FastAPI`, `fastapi.Request`, `fastapi.Response`, `fastapi.middleware.cors.CORSMiddleware`, `starlette.middleware.base.BaseHTTPMiddleware`

