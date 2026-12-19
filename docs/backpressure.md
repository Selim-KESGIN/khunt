# backpressure.py
**Path:** `/home/gm/_rag_system_pro/backpressure.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 10

---

## Imports

- `config.get_config`
- `datetime.UTC`
- `datetime.datetime`
- `logging`
- `psycopg2`
- `re`
- `redis`
- `time`
- `typing.Any`

## Class: `BackpressureManager`

Backpressure ve rate limiting yoneticisi.

Token bucket + kuyruk monitor mekanizmasi.

Args:
    redis_client: Redis instance; None ise config'den olusturur.
    dsn: PostgreSQL DSN (Redis yoksa fallback).

Thread-Safety:
    Redis token bucket atomik (INCR/DECR); thread-safe.
    PostgreSQL fallback row-level lock ile thread-safe.

Security:
    tenant_id injection onlemi: sadece alfanumerik + underscore kabul edilir.

**Methods:** 9

### `BackpressureManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 79–103 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `from_url()`, `get_config()`, `ping()`, `info()`, `warning()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 105–113 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `publish_event()`, `poll_pending_events()`, `mark_published()`, `mark_failed()` |

**Signature:**
```python
def _connect(self):
```

PostgreSQL baglantisi olustur.

Returns:
    psycopg2 connection.
    
Caller's responsibility: Baglantiyi kapatmak (conn.close() veya context manager).

**Calls:** `connect()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager._sanitize_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 115–118 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `consume_tokens()`, `_get_tokens()` |

**Signature:**
```python
def _sanitize_tenant(self, tenant_id: str) -> str:
```

Tenant ID sanitization.

**Calls:** `sub()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager.get_queue_status()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 120–165 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `allow_ingest()`, `health()` |

**Signature:**
```python
def get_queue_status(self, tenant_id: str | None = None) -> dict[str, Any]:
```

Kuyruk durumunu getir.

Args:
    tenant_id: Tenant filtresi.

Returns:
    Dict: total_pending, max_queue, utilization (0-1), paused.

**Calls:** `execute()`, `fetchone()`, `close()`, `get()`, `cursor()`, `_connect()`, `round()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager.allow_ingest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 167–204 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `test_allow_ingest()`, `test_allow_ingest_paused()`, `ingest_document_task()` |

**Signature:**
```python
def allow_ingest(self, tenant_id: str | None = None) -> bool:
```

Ingestion izin veriliyor mu?

Kontroller:
    1. Backpressure enabled mi?
    2. Kuyruk doluluk < pause_threshold mu?
    3. Token bucket'ta yeterli token var mi?

Args:
    tenant_id: Tenant ID.

Returns:
    bool: True ise izin verilir.

**Calls:** `get()`, `get_queue_status()`, `debug()`, `_get_tokens()`, `warning()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager.consume_tokens()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 206–270 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `consume_tokens()`, `test_consume_tokens_pg()`, `test_consume_tokens_pg_insufficient()`, `ingest_document_task()` |

**Signature:**
```python
def consume_tokens(
```

Token bucket'tan token tuket.

Args:
    tenant_id: Tenant ID.
    tokens: Tuketilecek token sayisi.

Returns:
    bool: True ise basarili tuketim.

Side Effects:
    Redis DECR veya PostgreSQL UPDATE.

**Calls:** `decrby()`, `execute()`, `fetchone()`, `close()`, `cursor()`, `rollback()`, `incrby()`, `_sanitize_tenant()`, `_connect()`, `consume_tokens()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager._get_tokens()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 272–314 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `allow_ingest()` |

**Signature:**
```python
def _get_tokens(self, tenant_id: str | None = None) -> int:
```

Mevcut token sayisini getir (refill uygula).

**Calls:** `execute()`, `fetchone()`, `min()`, `close()`, `get()`, `total_seconds()`, `cursor()`, `int()`, `_sanitize_tenant()`, `time()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager._init_bucket()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 316–335 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `consume_tokens()`, `_get_tokens()` |

**Signature:**
```python
def _init_bucket(self, tenant_id: str) -> None:
```

Token bucket row'u olustur.

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `commit()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`


### `BackpressureManager.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/backpressure.py` |
| **Line** | 337–354 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Backpressure saglik kontrolu.

**Calls:** `str()`, `type()`, `get_queue_status()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `config.get_config`, `redis`

