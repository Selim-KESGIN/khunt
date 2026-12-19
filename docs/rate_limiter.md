# rate_limiter.py
**Path:** `/home/gm/_rag_system_pro/api/rate_limiter.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `cachetools`
- `logging`
- `os`
- `redis`
- `threading`
- `time`

## Class: `RateLimiter`

Sliding window rate limiter.

Redis-backed (uretim) veya in-memory (gelistirme).

Args:
    requests_per_minute: Dakikada izin verilen istek sayisi.
    key_prefix: Redis key prefix.

**Methods:** 4

### `RateLimiter.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/rate_limiter.py` |
| **Line** | 37–62 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `int()`, `ping()`, `getenv()`, `info()`, `TTLCache()`, `Lock()`, `Redis()`

**Imports:** `logging`, `threading`, `time`, `cachetools`, `redis`, `os`


### `RateLimiter.is_allowed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/rate_limiter.py` |
| **Line** | 64–75 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `check_rate_limit()` |

**Signature:**
```python
def is_allowed(self, client_id: str) -> bool:
```

Istek izinli mi kontrol et.

Args:
    client_id: IP adresi veya API key.

Returns:
    bool: True = izin verildi.

**Calls:** `_redis_is_allowed()`, `_local_is_allowed()`

**Imports:** `logging`, `threading`, `time`, `cachetools`, `redis`, `os`


### `RateLimiter._redis_is_allowed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/rate_limiter.py` |
| **Line** | 77–95 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `is_allowed()` |

**Signature:**
```python
def _redis_is_allowed(self, client_id: str) -> bool:
```

Redis sliding window kontrolu.

**Calls:** `execute()`, `str()`, `pipeline()`, `expire()`, `time()`, `zcard()`, `zadd()`, `zremrangebyscore()`

**Imports:** `logging`, `threading`, `time`, `cachetools`, `redis`, `os`


### `RateLimiter._local_is_allowed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/rate_limiter.py` |
| **Line** | 97–111 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `is_allowed()` |

**Signature:**
```python
def _local_is_allowed(self, client_id: str) -> bool:
```

In-memory sliding window kontrolu.

**Calls:** `time()`, `append()`, `len()`, `get()`

**Imports:** `logging`, `threading`, `time`, `cachetools`, `redis`, `os`

