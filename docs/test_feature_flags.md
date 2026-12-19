# test_feature_flags.py
**Path:** `/home/gm/_rag_system_pro/tests/test_feature_flags.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `feature_flags.EnvFeatureStore`
- `feature_flags.RedisFeatureStore`
- `feature_flags.is_feature_enabled`
- `os`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_env_feature_store()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feature_flags.py` |
| **Line** | 8–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_env_feature_store():
```

Test reading feature flags from environment variables.

**Calls:** `EnvFeatureStore()`, `dict()`, `is_enabled()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `feature_flags.EnvFeatureStore`, `feature_flags.RedisFeatureStore`, `feature_flags.is_feature_enabled`


### `test_redis_feature_store_fallback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feature_flags.py` |
| **Line** | 25–31 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_redis_feature_store_fallback():
```

Test that RedisFeatureStore falls back to EnvFeatureStore if Redis is unavailable.

**Calls:** `is_enabled()`, `RedisFeatureStore()`, `dict()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `feature_flags.EnvFeatureStore`, `feature_flags.RedisFeatureStore`, `feature_flags.is_feature_enabled`


### `test_redis_feature_store_success()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feature_flags.py` |
| **Line** | 34–43 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_redis_feature_store_success(mock_redis):
```

Test reading feature flags from Redis.

**Calls:** `MagicMock()`, `is_enabled()`, `RedisFeatureStore()`, `assert_called_once_with()`, `patch()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `feature_flags.EnvFeatureStore`, `feature_flags.RedisFeatureStore`, `feature_flags.is_feature_enabled`


### `test_is_feature_enabled_helper()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feature_flags.py` |
| **Line** | 45–48 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_is_feature_enabled_helper():
```

Test the global helper function.

**Calls:** `dict()`, `is_feature_enabled()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `feature_flags.EnvFeatureStore`, `feature_flags.RedisFeatureStore`, `feature_flags.is_feature_enabled`

