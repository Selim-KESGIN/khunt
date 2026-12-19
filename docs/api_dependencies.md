# api_dependencies.py
**Path:** `/home/gm/_rag_system_pro/api/api_dependencies.py`
**Functions:** 8 | **Classes:** 5
**Chunks:** 33

---

## Imports

- `api.rate_limiter.RateLimiter`
- `collections.abc.Generator`
- `config.get_config`
- `embedder_factory.EmbedderFactory`
- `fastapi.Depends`
- `fastapi.HTTPException`
- `fastapi.Header`
- `fastapi.Request`
- `logging`
- `metrics.MetricsCollector`
- `os`
- `psycopg2`
- `qdrant_manager.QdrantManager`
- `re`
- `session_manager.SessionManager`
- `sys`
- `typing.Any`
- `typing.Optional`

## Functions

### `get_current_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 121–140 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `test_tenant_extraction_default()`, `test_tenant_extraction_valid()`, `test_tenant_extraction_invalid()` |

**Signature:**
```python
def get_current_tenant(
```

Istemciden gelen Tenant ID'yi dondurur.

Varsayilan: 'default'.
Format dogrulamasi yapilir.

**Calls:** `match()`, `Header()`, `HTTPException()`, `lower()`, `strip()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `get_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 146–162 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def get_db(tenant: str = Depends(get_current_tenant)) -> Generator[DBDependency, None, None]:
```

FastAPI dependency olarak DB baglantisi.

Yields:
    DBDependency: Bagli veritabani dependency'si.

**Calls:** `execute()`, `close()`, `cursor()`, `isinstance()`, `Depends()`, `DBDependency()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `get_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 215–225 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def get_embedder() -> Generator[EmbedderDependency, None, None]:
```

FastAPI dependency olarak embedder.

Yields:
    EmbedderDependency: Hazir embedder dependency'si.

**Calls:** `unload()`, `EmbedderDependency()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `get_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 266–276 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def get_qdrant() -> Generator[QdrantDependency, None, None]:
```

FastAPI dependency olarak Qdrant.

Yields:
    QdrantDependency: Hazir Qdrant dependency'si.

**Calls:** `close()`, `QdrantDependency()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `get_client_ip()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 286–298 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `check_rate_limit()` |

**Signature:**
```python
def get_client_ip(request: Request) -> str:
```

Istemci IP adresini al.

X-Forwarded-For header'i varsa kullanir; yoksa
dogrudan baglanti IP'sini dondurur.

Security:
    X-Forwarded-For guvenilir proxy'den geldiginden emin olun.

**Calls:** `strip()`, `get()`, `split()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `check_rate_limit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 305–318 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `search_endpoint()`, `search_suggestions_endpoint()`, `list_search_sources_endpoint()`, `register_source_endpoint()`, `reload_sources_endpoint()`, `rag_chat_endpoint()`, `rag_endpoint()`, `rag_stream_endpoint()` |

**Signature:**
```python
def check_rate_limit(request: Request) -> None:
```

Rate limit kontrolu.

Raises:
    HTTPException: 429 Too Many Requests.

**Calls:** `get_client_ip()`, `warning()`, `HTTPException()`, `is_allowed()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `get_metrics_collector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 367–370 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def get_metrics_collector() -> Generator[MetricsDependency, None, None]:
```

FastAPI dependency olarak MetricsCollector.

**Calls:** `MetricsDependency()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `get_session_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 392–395 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def get_session_manager() -> Generator[SessionManagerDependency, None, None]:
```

FastAPI dependency olarak SessionManager.

**Calls:** `SessionManagerDependency()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


## Class: `DBDependency`

PostgreSQL baglanti bagimliligi.

    Her istek icin yeni baglanti acar; context manager ile
otomatik kapatma saglar.

    Kullanim:
        @router.get("/items")
        async def list_items(db=Depends(get_db)):
            with db.cursor() as cur:
                cur.execute("SELECT * FROM ...")

    Performance:
        ~5-10 ms baglanti acma suresi.
        Production'da connection pool onerilir.

    Security:
        - Baglanti DSN'i loglanmaz (masked).
        - SQL injection icin paramet

**Methods:** 8

### `DBDependency.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 65–67 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `_connect()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 69–82 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `publish_event()`, `poll_pending_events()`, `mark_published()`, `mark_failed()` |

**Signature:**
```python
def _connect(self) -> None:
```

PostgreSQL'e baglan.

**Calls:** `error()`, `get_config()`, `HTTPException()`, `connect()`, `debug()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency.cursor()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 84–88 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_postgresql()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `_count_docs()`, `record_search()`, `_get_popular_suggestions()` |

**Signature:**
```python
def cursor(self, *args, **kwargs) -> "psycopg2.extensions.cursor":
```

Cursor olustur.

**Calls:** `_connect()`, `cursor()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency.commit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 90–93 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `consume_tokens()`, `_init_bucket()`, `publish_event()`, `mark_published()`, `mark_failed()`, `_ensure_db()`, `_remove()`, `_clear_all()` |

**Signature:**
```python
def commit(self) -> None:
```

Transaction commit.

**Calls:** `commit()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency.rollback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 95–98 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `consume_tokens()`, `publish_event()`, `register()`, `start_processing()`, `mark_completed()`, `mark_failed()`, `recover_zombie_records()`, `add()` |

**Signature:**
```python
def rollback(self) -> None:
```

Transaction rollback.

**Calls:** `rollback()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 100–104 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

Baglantiyi kapat.

**Calls:** `debug()`, `close()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 106–107 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self):
```

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `DBDependency.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 109–114 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __exit__(self, exc_type, exc_val, exc_tb):
```

**Calls:** `close()`, `commit()`, `rollback()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


## Class: `EmbedderDependency`

Embedder bagimliligi.

Lazy yukleme ile embedder olusturur. ONNX destegi opsiyoneldir.

Kullanim:
    @router.post("/search")
    async def search(req: SearchRequest, embedder=Depends(get_embedder)):
        vectors = embedder.embed(req.query)

Performance:
    - Ilk yukleme: ~3-10 sn (model boyutuna bagli)
    - Sonraki cagrilar: ~50-200 ms (cache'den)

Security:
    - Model dosyalari diskten yuklenir; kullanici girdisi etkilemez.

**Methods:** 3

### `EmbedderDependency.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 187–190 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, use_onnx: bool = False, onnx_path: str | None = None) -> None:
```

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `EmbedderDependency.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 192–205 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self) -> "EmbedderInterface":
```

Embedder instance'i dondur (lazy loading).

**Calls:** `debug()`, `error()`, `create()`, `HTTPException()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `EmbedderDependency.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 207–212 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

Embedder'i bellekten kaldir.

**Calls:** `unload()`, `debug()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


## Class: `MetricsDependency`

MetricsCollector singleton bagimliligi.

    Tum API endpoint'leri tarafindan paylasilan merkezi metrik
toplayici. Tek instance uzerinden tum metrikler kaydedilir;
Prometheus scraping endpoint'i ayni instance'dan okur.

    Kullanim:
        @router.post("/search")
        async def search(req: SearchRequest, metrics=Depends(get_metrics_collector)):
            t0 = time.time()
            results = await do_search(req.query)
            metrics.record_search(time.time() - t0, len(results))

**Methods:** 4

### `MetricsDependency.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 348–352 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `info()`, `MetricsCollector()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `MetricsDependency.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 354–356 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self) -> "MetricsCollector":
```

Singleton MetricsCollector dondur.

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `MetricsDependency.format_prometheus()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 358–360 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `start_http_server()`, `format_prometheus()`, `metrics_prometheus_endpoint()` |

**Signature:**
```python
def format_prometheus(self) -> str:
```

Prometheus formatinda metrikleri dondur.

**Calls:** `format_prometheus()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `MetricsDependency.get_summary()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 362–364 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_get_real_timeseries()`, `get_cache_performance()`, `get_summary()`, `get_metrics()` |

**Signature:**
```python
def get_summary(self) -> dict[str, Any]:
```

JSON-uyumlu metrik ozetini dondur.

**Calls:** `get_summary()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


## Class: `QdrantDependency`

Qdrant baglanti bagimliligi.

Her istek icin yeni baglanti acar/kapatir.

Performance:
    ~10-50 ms baglanti suresi.

**Methods:** 3

### `QdrantDependency.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 241–242 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `QdrantDependency.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 244–256 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self) -> "QdrantManager":
```

QdrantManager instance'i dondur.

**Calls:** `QdrantManager()`, `error()`, `HTTPException()`, `connect()`, `ConnectionError()`, `debug()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `QdrantDependency.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 258–263 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

Qdrant baglantisini kapat.

**Calls:** `debug()`, `disconnect()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


## Class: `SessionManagerDependency`

SessionManager singleton bagimliligi.

**Methods:** 2

### `SessionManagerDependency.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 382–386 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `info()`, `SessionManager()`

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`


### `SessionManagerDependency.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_dependencies.py` |
| **Line** | 388–390 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self) -> "SessionManager":
```

Singleton SessionManager dondur.

**Imports:** `logging`, `os`, `sys`, `collections.abc.Generator`, `typing.Any`, `typing.Optional`, `fastapi.Header`, `fastapi.HTTPException`

