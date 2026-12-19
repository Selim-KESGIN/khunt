# feature_flags.py
**Path:** `/home/gm/_rag_system_pro/feature_flags.py`
**Functions:** 2 | **Classes:** 3
**Chunks:** 9

---

## Imports

- `abc.ABC`
- `abc.abstractmethod`
- `logging`
- `os`
- `redis`
- `threading`

## Functions

### `get_feature_flag_client()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feature_flags.py` |
| **Line** | 69–78 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `is_feature_enabled()` |

**Signature:**
```python
def get_feature_flag_client() -> FeatureFlagClient:
```

**Calls:** `EnvFeatureStore()`, `getenv()`, `RedisFeatureStore()`

**Imports:** `logging`, `os`, `threading`, `abc.ABC`, `abc.abstractmethod`, `redis`


### `is_feature_enabled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feature_flags.py` |
| **Line** | 80–83 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_is_feature_enabled_helper()` |

**Signature:**
```python
def is_feature_enabled(name: str, default: bool = False) -> bool:
```

Helper method to check if a feature is enabled.

**Calls:** `get_feature_flag_client()`, `is_enabled()`

**Imports:** `logging`, `os`, `threading`, `abc.ABC`, `abc.abstractmethod`, `redis`


## Class: `EnvFeatureStore`

Cevre degiskenlerinden flag durumunu okur.

**Methods:** 1

### `EnvFeatureStore.is_enabled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feature_flags.py` |
| **Line** | 20–32 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `is_enabled()`, `is_feature_enabled()`, `test_env_feature_store()`, `test_redis_feature_store_fallback()`, `test_redis_feature_store_success()` |

**Signature:**
```python
def is_enabled(self, name: str, default: bool = False) -> bool:
```

**Calls:** `getenv()`, `lower()`, `upper()`, `replace()`

**Imports:** `logging`, `os`, `threading`, `abc.ABC`, `abc.abstractmethod`, `redis`


## Class: `FeatureFlagClient`

Sistem genelinde feature flag'leri yoneten temel sinif.

**Methods:** 1

### `FeatureFlagClient.is_enabled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feature_flags.py` |
| **Line** | 12–14 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `is_enabled()`, `is_feature_enabled()`, `test_env_feature_store()`, `test_redis_feature_store_fallback()`, `test_redis_feature_store_success()` |

**Signature:**
```python
def is_enabled(self, name: str, default: bool = False) -> bool:
```

Bir ozelligin acik olup olmadigini doner.

**Calls:** `RuntimeError()`

**Imports:** `logging`, `os`, `threading`, `abc.ABC`, `abc.abstractmethod`, `redis`


## Class: `RedisFeatureStore`

Redis tabanli dinamik feature flag sistemi.

**Methods:** 2

### `RedisFeatureStore.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feature_flags.py` |
| **Line** | 38–49 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, redis_url: str):
```

**Calls:** `from_url()`, `info()`, `EnvFeatureStore()`, `warning()`

**Imports:** `logging`, `os`, `threading`, `abc.ABC`, `abc.abstractmethod`, `redis`


### `RedisFeatureStore.is_enabled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feature_flags.py` |
| **Line** | 51–62 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `is_enabled()`, `is_feature_enabled()`, `test_env_feature_store()`, `test_redis_feature_store_fallback()`, `test_redis_feature_store_success()` |

**Signature:**
```python
def is_enabled(self, name: str, default: bool = False) -> bool:
```

**Calls:** `error()`, `lower()`, `is_enabled()`, `get()`

**Imports:** `logging`, `os`, `threading`, `abc.ABC`, `abc.abstractmethod`, `redis`

