# api.py
**Path:** `/home/gm/_rag_system_pro/api/api.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `api.api_dependencies.SessionManagerDependency`
- `api.api_exceptions.setup_exception_handlers`
- `api.api_middleware.setup_middleware`
- `api.api_models.BaseResponse`
- `api.routes.analytics.router`
- `api.routes.documents.router`
- `api.routes.ingest.router`
- `api.routes.search.router`
- `api.routes.system.router`
- `config.get_config`
- `contextlib.asynccontextmanager`
- `fastapi.FastAPI`
- `logging`
- `os`
- `sys`
- `time`

## Functions

### `lifespan()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api.py` |
| **Line** | 74–120 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
async def lifespan(app: FastAPI) -> None:
```

ASGI lifespan context manager.

Startup:
    - Config validasyonu
    - Bagimlilik kontrolu

Shutdown:
    - Kaynak temizligi

**Calls:** `SessionManagerDependency()`, `start_cleanup_job()`, `get()`, `error()`, `get_config()`, `stop_cleanup_job()`, `info()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `time`, `contextlib.asynccontextmanager`, `api.api_exceptions.setup_exception_handlers`, `api.api_middleware.setup_middleware`, `api.api_models.BaseResponse`


### `root()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api.py` |
| **Line** | 169–181 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `_mobile_header()` |

**Signature:**
```python
async def root() -> dict:
```

API kok endpoint'i.

Returns:
    API versiyon ve dokumantasyon linkleri.

**Calls:** `get()`

**Imports:** `logging`, `os`, `sys`, `time`, `contextlib.asynccontextmanager`, `api.api_exceptions.setup_exception_handlers`, `api.api_middleware.setup_middleware`, `api.api_models.BaseResponse`

