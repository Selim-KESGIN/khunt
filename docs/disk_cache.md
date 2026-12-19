# disk_cache.py
**Path:** `/home/gm/_rag_system_pro/disk_cache.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 17

---

## Imports

- `abc.ABC`
- `abc.abstractmethod`
- `hashlib`
- `logging`
- `time`
- `typing.Any`
- `typing.Generic`
- `typing.TypeVar`

## Class: `DiskCache`

Generic disk-backed cache with TTL and hit/miss tracking.

Ortak davranislar:
  - compute_key: SHA-256 deterministic hash.
  - _is_expired: TTL kontrolu.
  - get_stats: Hit/miss/stats aggregation.
  - health: Saglik durumu raporu.

Alt siniflarin implemente etmesi gereken (backend-specific):
  - _load(key) -> Optional[T]
  - _store(key, value)
  - _exists(key) -> bool
  - _remove(key)
  - _clear_all()
  - _touch(key)           (access metadata guncelleme)
  - _created_at(key) -> Optional[float]

**Methods:** 16

### `DiskCache.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 67–70 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, ttl_seconds: int = 0) -> None:
```

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache.compute_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 77–92 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_encode_with_cache()`, `test_compute_key_returns_sha256_hex()`, `test_compute_key_deterministic()`, `test_compute_key_different_texts_different_keys()`, `test_embedding_cache_compute_key_consistency()`, `test_query_cache_compute_key_lowercase_normalization()`, `test_query_cache_compute_key_different_queries_different_keys()` |

**Signature:**
```python
def compute_key(text: str) -> str:
```

Metinden deterministic cache key uret (SHA-256).

Args:
    text: Cache'lenecek metin (sorgu, dokuman parcasi, vb.).

Returns:
    SHA-256 hex digest string (64 karakter).

Security:
    Hash tek yonludur; key'den orijinal metin elde edilemez.
    Ayni metin her zaman ayni key'i uretir (deterministic).

**Calls:** `encode()`, `sha256()`, `hexdigest()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._is_expired()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 98–110 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _is_expired(self, created_at: float) -> bool:
```

Entry'nin TTL'si gecmis mi kontrol et.

Args:
    created_at: Entry olusturulma zamani (Unix timestamp).

Returns:
    True: TTL gecmis (entry silinmeli).
    False: Entry gecerli.

**Calls:** `time()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 116–146 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self, key: str) -> T | None:
```

Cache'den deger al; TTL kontrolu dahil.

Pipeline:
    1. Backend'den degeri yukle.
    2. Yoksa miss sayacini artir, None don.
    3. Varsa TTL kontrol et; gecmissa sil, miss say.
    4. Gecerliyse hit say, _touch guncelle, deger don.

Args:
    key: compute_key() ile uretilmis hash string.

Returns:
    Cache'deki deger (T) veya None (miss/expire).

**Calls:** `_is_expired()`, `_load()`, `_created_at()`, `debug()`, `_remove()`, `_touch()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache.has()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 152–170 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_concrete_cache_has_existing_key()`, `test_concrete_cache_has_missing_key()`, `test_embedding_cache_has_with_ttl()`, `test_query_cache_has_existing_key()`, `test_query_cache_clear_removes_all()` |

**Signature:**
```python
def has(self, key: str) -> bool:
```

Key cache'de var mi? (TTL kontrolu dahil).

Args:
    key: compute_key() ile uretilmis hash string.

Returns:
    True: Key var ve TTL gecmemis.
    False: Key yok veya TTL gecmis.

**Calls:** `_is_expired()`, `_remove()`, `_exists()`, `_created_at()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache.clear()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 176–181 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `clear_cache()`, `clear()`, `clear()`, `extract_legal_references()`, `clear_cache()`, `_clear_all()`, `clear()`, `unload()` |

**Signature:**
```python
def clear(self) -> None:
```

Tum cache'i temizle; hit/miss sayaclarini sifirla.

**Calls:** `info()`, `_clear_all()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 187–201 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

Cache istatistiklerini dondur.

Returns:
    Dict: size, hits, misses, hit_ratio, ttl_seconds.

**Calls:** `round()`, `_size()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 207–228 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Cache saglik durumunu dondur.

Returns:
    Dict: status, component, message, stats.

**Calls:** `get_stats()`, `join()`, `append()`

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._store()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 235–242 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_concrete_cache_put_and_get()`, `test_concrete_cache_has_existing_key()`, `test_concrete_cache_clear_resets_all()`, `test_concrete_cache_ttl_expires_entry()` |

**Signature:**
```python
def _store(self, key: str, value: T) -> None:
```

Key-value ciftini backend'e kaydet.

Args:
    key: SHA-256 hash string.
    value: Cache'lenecek deger (tip T).

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 245–254 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self, key: str) -> T | None:
```

Backend'den key'e karsilik deger yukle.

Args:
    key: SHA-256 hash string.

Returns:
    Deger (T) veya None (key yok).

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 257–259 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `has()` |

**Signature:**
```python
def _exists(self, key: str) -> bool:
```

Key backend'de var mi?

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._remove()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 262–264 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _remove(self, key: str) -> None:
```

Tek bir key'i backend'den sil.

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._clear_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 267–269 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `clear()` |

**Signature:**
```python
def _clear_all(self) -> None:
```

Tum entry'leri backend'den sil.

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._touch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 272–274 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()` |

**Signature:**
```python
def _touch(self, key: str) -> None:
```

Key'in access metadata'sini guncelle (hit sayaci, last_accessed).

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._created_at()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 277–283 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _created_at(self, key: str) -> float | None:
```

Key'in olusturulma zamanini dondur (TTL kontrolu icin).

Returns:
    Unix timestamp veya None (key yoksa).

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`


### `DiskCache._size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/disk_cache.py` |
| **Line** | 286–288 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_stats()`, `test_concrete_cache_clear_resets_all()` |

**Signature:**
```python
def _size(self) -> int:
```

Toplam entry sayisini dondur.

**Imports:** `hashlib`, `logging`, `time`, `abc.ABC`, `abc.abstractmethod`, `typing.Any`, `typing.Generic`, `typing.TypeVar`

