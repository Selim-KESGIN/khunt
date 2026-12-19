# test_secrets_manager.py
**Path:** `/home/gm/_rag_system_pro/tests/test_secrets_manager.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `os`
- `secrets_manager.EnvSecretsManager`
- `secrets_manager.SecretsManager`
- `secrets_manager.VaultSecretsManager`
- `secrets_manager.resolve_secret_value`
- `time`
- `unittest.mock.patch`

## Functions

### `test_env_secrets_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_secrets_manager.py` |
| **Line** | 9–19 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_env_secrets_manager():
```

Test resolving secrets from environment variables.

**Calls:** `EnvSecretsManager()`, `get_secret()`, `dict()`

**Imports:** `os`, `time`, `unittest.mock.patch`, `secrets_manager.EnvSecretsManager`, `secrets_manager.SecretsManager`, `secrets_manager.VaultSecretsManager`, `secrets_manager.resolve_secret_value`


### `test_vault_secrets_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_secrets_manager.py` |
| **Line** | 21–26 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_vault_secrets_manager():
```

Test Vault secrets mock resolution.

**Calls:** `get_secret()`, `VaultSecretsManager()`

**Imports:** `os`, `time`, `unittest.mock.patch`, `secrets_manager.EnvSecretsManager`, `secrets_manager.SecretsManager`, `secrets_manager.VaultSecretsManager`, `secrets_manager.resolve_secret_value`


### `test_secrets_ttl_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_secrets_manager.py` |
| **Line** | 28–57 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_secrets_ttl_cache():
```

Test that TTL cache properly saves values and expires them.

**Calls:** `super()`, `DummySecretsManager()`, `get_secret()`, `sleep()`, `__init__()`

**Imports:** `os`, `time`, `unittest.mock.patch`, `secrets_manager.EnvSecretsManager`, `secrets_manager.SecretsManager`, `secrets_manager.VaultSecretsManager`, `secrets_manager.resolve_secret_value`


### `test_resolve_secret_value()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_secrets_manager.py` |
| **Line** | 59–75 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_resolve_secret_value():
```

Test the config resolution string matching.

**Calls:** `resolve_secret_value()`, `dict()`

**Imports:** `os`, `time`, `unittest.mock.patch`, `secrets_manager.EnvSecretsManager`, `secrets_manager.SecretsManager`, `secrets_manager.VaultSecretsManager`, `secrets_manager.resolve_secret_value`

