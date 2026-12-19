# test_disk_cache.py
**Path:** `/home/gm/_rag_system_pro/tests/test_disk_cache.py`
**Functions:** 0 | **Classes:** 4
**Chunks:** 36

---

## Imports

- `bge_embedder.EmbeddingCache`
- `disk_cache.DiskCache`
- `numpy`
- `os`
- `query_cache.QueryCache`
- `tempfile`
- `time`

## Class: `ConcreteDiskCache`

DiskCache[str] concrete implementasyonu — test icin.

**Methods:** 9

### `ConcreteDiskCache.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 25–28 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, ttl_seconds: int = 0):
```

**Calls:** `super()`, `__init__()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._store()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 30–32 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_concrete_cache_put_and_get()`, `test_concrete_cache_has_existing_key()`, `test_concrete_cache_clear_resets_all()`, `test_concrete_cache_ttl_expires_entry()` |

**Signature:**
```python
def _store(self, key: str, value: str) -> None:
```

**Calls:** `time()`, `__import__()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 34–38 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self, key: str):
```

**Calls:** `get()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 40–41 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `has()` |

**Signature:**
```python
def _exists(self, key: str) -> bool:
```

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._remove()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 43–45 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _remove(self, key: str) -> None:
```

**Calls:** `pop()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._clear_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 47–49 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `clear()` |

**Signature:**
```python
def _clear_all(self) -> None:
```

**Calls:** `clear()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._touch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 51–54 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()` |

**Signature:**
```python
def _touch(self, key: str) -> None:
```

**Calls:** `get()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._created_at()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 56–58 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _created_at(self, key: str):
```

**Calls:** `get()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `ConcreteDiskCache._size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 60–61 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_stats()`, `test_concrete_cache_clear_resets_all()` |

**Signature:**
```python
def _size(self) -> int:
```

**Calls:** `len()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


## Class: `TestDiskCacheAbstract`

DiskCache[T] abstract base testleri.

**Methods:** 9

### `TestDiskCacheAbstract.test_compute_key_returns_sha256_hex()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 67–75 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_compute_key_returns_sha256_hex(self):
```

compute_key: metinden 64 karakterli SHA-256 hex dondurur.

**Calls:** `len()`, `compute_key()`, `all()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_compute_key_deterministic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 77–85 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_compute_key_deterministic(self):
```

compute_key: ayni metin her zaman ayni key uretir.

**Calls:** `compute_key()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_compute_key_different_texts_different_keys()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 87–96 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_compute_key_different_texts_different_keys(self):
```

compute_key: farkli metinler farkli key uretir.

**Calls:** `compute_key()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_concrete_cache_put_and_get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 98–110 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_concrete_cache_put_and_get(self):
```

Concrete cache: put -> get roundtrip calisir.

**Calls:** `_store()`, `get()`, `ConcreteDiskCache()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_concrete_cache_miss_returns_none()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 112–120 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_concrete_cache_miss_returns_none(self):
```

Concrete cache: olmayan key icin None doner.

**Calls:** `get()`, `ConcreteDiskCache()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_concrete_cache_has_existing_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 122–130 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_concrete_cache_has_existing_key(self):
```

Concrete cache has: var olan key True doner.

**Calls:** `has()`, `_store()`, `ConcreteDiskCache()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_concrete_cache_has_missing_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 132–139 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_concrete_cache_has_missing_key(self):
```

Concrete cache has: olmayan key False doner.

**Calls:** `has()`, `ConcreteDiskCache()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_concrete_cache_clear_resets_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 141–152 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_concrete_cache_clear_resets_all(self):
```

Concrete cache clear: tum veriyi ve sayaclari sifirlar.

**Calls:** `get()`, `ConcreteDiskCache()`, `clear()`, `_store()`, `_size()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestDiskCacheAbstract.test_concrete_cache_ttl_expires_entry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 154–165 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_concrete_cache_ttl_expires_entry(self):
```

TTL: sure gecmis entry None doner.

**Calls:** `time()`, `_store()`, `get()`, `ConcreteDiskCache()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


## Class: `TestEmbeddingCache`

EmbeddingCache(DiskCache[np.ndarray]) testleri.

**Methods:** 8

### `TestEmbeddingCache.test_embedding_cache_put_and_get_vector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 175–186 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_put_and_get_vector(self):
```

EmbeddingCache: np.ndarray put -> get roundtrip calisir.

**Calls:** `get()`, `assert_array_equal()`, `EmbeddingCache()`, `put()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_returns_copy_not_reference()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 188–199 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_returns_copy_not_reference(self):
```

EmbeddingCache get: vektorun kopyasini doner.

**Calls:** `EmbeddingCache()`, `put()`, `get()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_miss_returns_none()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 201–208 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_miss_returns_none(self):
```

EmbeddingCache: olmayan key icin None doner.

**Calls:** `EmbeddingCache()`, `get()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_lru_eviction()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 210–224 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_lru_eviction(self):
```

EmbeddingCache: max_size asildiginda LRU evict calisir.

**Calls:** `EmbeddingCache()`, `put()`, `get()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_has_with_ttl()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 226–234 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_has_with_ttl(self):
```

EmbeddingCache has: TTL kontrolu dahil.

**Calls:** `EmbeddingCache()`, `has()`, `put()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_compute_key_consistency()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 236–246 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_compute_key_consistency(self):
```

EmbeddingCache compute_key: ayni metin ayni key.

**Calls:** `EmbeddingCache()`, `len()`, `compute_key()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_stats_after_operations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 248–261 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_stats_after_operations(self):
```

EmbeddingCache get_stats: hit/miss/size dogru raporlar.

**Calls:** `get()`, `EmbeddingCache()`, `get_stats()`, `put()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestEmbeddingCache.test_embedding_cache_health_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 263–272 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedding_cache_health_ok(self):
```

EmbeddingCache health: saglikli durum 'ok' raporlar.

**Calls:** `EmbeddingCache()`, `put()`, `array()`, `health()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


## Class: `TestQueryCache`

QueryCache(DiskCache[np.ndarray]) testleri.

**Methods:** 6

### `TestQueryCache.test_query_cache_put_and_get_vector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 282–297 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_cache_put_and_get_vector(self):
```

QueryCache: np.ndarray put -> get roundtrip calisir.

**Calls:** `get()`, `join()`, `remove()`, `exists()`, `QueryCache()`, `gettempdir()`, `put()`, `assert_array_almost_equal()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestQueryCache.test_query_cache_compute_key_lowercase_normalization()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 299–310 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_cache_compute_key_lowercase_normalization(self):
```

QueryCache compute_key: lowercase normalize eder.

**Calls:** `join()`, `remove()`, `exists()`, `QueryCache()`, `gettempdir()`, `compute_key()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestQueryCache.test_query_cache_compute_key_different_queries_different_keys()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 312–323 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_cache_compute_key_different_queries_different_keys(self):
```

QueryCache compute_key: farkli sorgular farkli key.

**Calls:** `join()`, `remove()`, `exists()`, `QueryCache()`, `gettempdir()`, `compute_key()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestQueryCache.test_query_cache_has_existing_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 325–336 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_cache_has_existing_key(self):
```

QueryCache has: var olan key True.

**Calls:** `join()`, `remove()`, `exists()`, `QueryCache()`, `gettempdir()`, `has()`, `put()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestQueryCache.test_query_cache_clear_removes_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 338–350 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_cache_clear_removes_all(self):
```

QueryCache clear: tum entry'leri siler.

**Calls:** `join()`, `get()`, `remove()`, `exists()`, `QueryCache()`, `gettempdir()`, `clear()`, `has()`, `put()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`


### `TestQueryCache.test_query_cache_stats_returns_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_disk_cache.py` |
| **Line** | 352–368 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_cache_stats_returns_dict(self):
```

QueryCache get_stats: Dict dondurur.

**Calls:** `get()`, `join()`, `remove()`, `exists()`, `QueryCache()`, `gettempdir()`, `isinstance()`, `get_stats()`, `put()`, `array()`

**Imports:** `os`, `numpy`, `bge_embedder.EmbeddingCache`, `disk_cache.DiskCache`, `query_cache.QueryCache`, `time`, `tempfile`, `tempfile`

