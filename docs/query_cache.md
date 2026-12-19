# query_cache.py
**Path:** `/home/gm/_rag_system_pro/query_cache.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 24

---

## Imports

- `cachetools.TTLCache`
- `disk_cache.DiskCache`
- `hashlib`
- `logging`
- `numpy`
- `os`
- `pathlib.Path`
- `redis`
- `sqlite3`
- `time`
- `typing.Any`

## Class: `QueryCache`

SQLite tabanli query embedding cache (DiskCache ortaklasmali).

Ortak davranislar (TTL, hit/miss, stats, health)
DiskCache[np.ndarray]'ten miras alinir.
Bu sinif SQLite backend + query_preview'u implemente eder.

Args:
    db_path: SQLite dosya yolu; varsayilan ./.cache/query_cache.db
    ttl_seconds: Time-to-live; varsayilan 300 (5 dakika).
    vector_size: Beklenen vektor boyutu; varsayilan 1024 (BGE-M3).

Performance:
    - get/put: ~1-2ms (local SQLite).
    - Cache hit: ~1-2ms + numpy deser

**Methods:** 23

### `QueryCache.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 78–115 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `_default_db_path()`, `get()`, `from_url()`, `ping()`, `TTLCache()`, `_ensure_db()`, `info()`, `__init__()`, `warning()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._default_db_path()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 118–126 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()` |

**Signature:**
```python
def _default_db_path() -> str:
```

Varsayilan cache DB yolunu dondur.

Returns:
    str: ./.cache/query_cache.db

**Calls:** `mkdir()`, `Path()`, `str()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._ensure_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 128–164 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()` |

**Signature:**
```python
def _ensure_db(self) -> None:
```

SQLite tablosunu olustur (yoksa).

Side Effects:
    - DB dosyasi ve dizinler olusturulur.
    - Cache tablosu ve index'ler olusturulur.
    - Dosya permission 0o600 ayarlanir (güvenlik).

**Calls:** `execute()`, `close()`, `connect()`, `debug()`, `umask()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.compute_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 167–182 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_encode_with_cache()`, `test_compute_key_returns_sha256_hex()`, `test_compute_key_deterministic()`, `test_compute_key_different_texts_different_keys()`, `test_embedding_cache_compute_key_consistency()`, `test_query_cache_compute_key_lowercase_normalization()`, `test_query_cache_compute_key_different_queries_different_keys()` |

**Signature:**
```python
def compute_key(query: str) -> str:
```

Sorgu metninden deterministic cache key uret (override).

DiskCache.compute_key'den farkli olarak lowercase normalize
eder; boylece 'Kanun' ve 'kanun' ayni key'i uretir.

Args:
    query: Cache'lenecek sorgu metni.

Returns:
    SHA-256 hex digest string (64 karakter).

**Calls:** `sha256()`, `encode()`, `hexdigest()`, `lower()`, `strip()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._store()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 188–190 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_concrete_cache_put_and_get()`, `test_concrete_cache_has_existing_key()`, `test_concrete_cache_clear_resets_all()`, `test_concrete_cache_ttl_expires_entry()` |

**Signature:**
```python
def _store(self, key: str, value: np.ndarray) -> None:
```

QueryCache.put cagirarak kayit yapar.

**Calls:** `put()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 192–203 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self, key: str) -> np.ndarray | None:
```

SQLite'den vektor yukle.

**Calls:** `execute()`, `fetchone()`, `close()`, `connect()`, `_deserialize()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 205–214 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `has()` |

**Signature:**
```python
def _exists(self, key: str) -> bool:
```

**Calls:** `fetchone()`, `execute()`, `connect()`, `close()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._remove()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 216–222 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _remove(self, key: str) -> None:
```

**Calls:** `execute()`, `connect()`, `close()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._clear_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 224–230 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `clear()` |

**Signature:**
```python
def _clear_all(self) -> None:
```

**Calls:** `execute()`, `connect()`, `close()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._touch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 232–243 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()` |

**Signature:**
```python
def _touch(self, key: str) -> None:
```

Hit sayaci ve last_accessed guncelle.

**Calls:** `execute()`, `close()`, `time()`, `connect()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._created_at()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 245–255 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _created_at(self, key: str) -> float | None:
```

**Calls:** `close()`, `execute()`, `connect()`, `fetchone()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 257–263 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_stats()`, `test_concrete_cache_clear_resets_all()` |

**Signature:**
```python
def _size(self) -> int:
```

**Calls:** `fetchone()`, `execute()`, `connect()`, `close()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._serialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 265–274 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `put()`, `_store_sqlite()` |

**Signature:**
```python
def _serialize(self, vector: np.ndarray) -> bytes:
```

numpy vektorunu SQLite BLOB'a cevir.

Args:
    vector: (N,) boyutlu float32 numpy array.

Returns:
    bytes: struct.pack ile float32 array.

**Calls:** `tobytes()`, `astype()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._deserialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 276–285 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_load()`, `get()` |

**Signature:**
```python
def _deserialize(self, blob: bytes) -> np.ndarray:
```

SQLite BLOB'tan numpy vektoru olustur.

Args:
    blob: struct.pack ile olusturulmus bytes.

Returns:
    np.ndarray: (vector_size,) boyutlu float32 array.

**Calls:** `frombuffer()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._preview()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 287–299 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_store_sqlite()` |

**Signature:**
```python
def _preview(self, query: str) -> str:
```

Sorgudan PII-maskelemis onizleme uret.

Args:
    query: Orijinal sorgu metni.

Returns:
    str: Son PREVIEW_MAX_LEN karakter (PII korumasi icin
         bas kisim gizlenir).

**Calls:** `len()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 301–373 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self, key: str) -> np.ndarray | None:
```

Cache'den embedding vektoru al (L1 -> L3 -> L2).

**Calls:** `_store_sqlite()`, `execute()`, `fetchone()`, `close()`, `setex()`, `get()`, `time()`, `connect()`, `debug()`, `_deserialize()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.put()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 375–398 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `process_stream()`, `_store()`, `put_batch()`, `cpu_producer()`, `gpu_worker()`, `test_embedding_cache_put_and_get_vector()`, `test_embedding_cache_returns_copy_not_reference()`, `test_embedding_cache_lru_eviction()` |

**Signature:**
```python
def put(self, key: str, vector: np.ndarray, query: str = "") -> None:
```

Cache'e embedding vektoru ekle (L1, L3 ve L2).

**Calls:** `_store_sqlite()`, `setex()`, `_serialize()`, `len()`, `debug()`, `warning()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache._store_sqlite()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 400–421 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `put()` |

**Signature:**
```python
def _store_sqlite(self, key: str, vector: np.ndarray, query: str):
```

**Calls:** `execute()`, `close()`, `_serialize()`, `_preview()`, `time()`, `connect()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.has()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 423–457 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `test_concrete_cache_has_existing_key()`, `test_concrete_cache_has_missing_key()`, `test_embedding_cache_has_with_ttl()`, `test_query_cache_has_existing_key()`, `test_query_cache_clear_removes_all()` |

**Signature:**
```python
def has(self, key: str) -> bool:
```

**Calls:** `execute()`, `fetchone()`, `close()`, `exists()`, `time()`, `connect()`, `debug()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.clear()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 459–487 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `clear_cache()`, `clear()`, `clear()`, `extract_legal_references()`, `clear_cache()`, `_clear_all()`, `clear()`, `unload()` |

**Signature:**
```python
def clear(self) -> None:
```

**Calls:** `execute()`, `close()`, `delete()`, `error()`, `scan()`, `clear()`, `connect()`, `info()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.cleanup_expired()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 489–511 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_cleanup_loop()`, `test_session_manager_ttl()` |

**Signature:**
```python
def cleanup_expired(self) -> int:
```

TTL'si gecmis entry'leri temizle.

Returns:
    int: Silinen entry sayisi.

**Calls:** `execute()`, `close()`, `time()`, `connect()`, `info()`, `commit()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 513–551 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

Cache istatistiklerini dondur.

Returns:
    Dict: size, hits, misses, hit_ratio, db_path, ttl_seconds,
          oldest_entry_age_sec, db_size_kb.

**Calls:** `execute()`, `fetchone()`, `close()`, `getsize()`, `time()`, `connect()`, `round()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`


### `QueryCache.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_cache.py` |
| **Line** | 553–587 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Cache saglik durumunu dondur.

Returns:
    Dict: status, component, message, stats.

**Calls:** `exists()`, `get_stats()`, `join()`, `append()`

**Imports:** `hashlib`, `logging`, `os`, `sqlite3`, `time`, `pathlib.Path`, `typing.Any`, `numpy`

