# secrets_manager.py
**Path:** `/home/gm/_rag_system_pro/secrets_manager.py`
**Functions:** 2 | **Classes:** 3
**Chunks:** 11

---

## Imports

- `abc.ABC`
- `abc.abstractmethod`
- `logging`
- `os`
- `re`
- `threading`
- `time`

## Functions

### `get_secrets_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 84–100 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `resolve_secret_value()` |

**Signature:**
```python
def get_secrets_manager() -> SecretsManager:
```

**Calls:** `EnvSecretsManager()`, `int()`, `getenv()`, `VaultSecretsManager()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


### `resolve_secret_value()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 102–128 |
| **Type** | function |
| **Complexity** | 4  |
| **Called by** | `__post_init__()`, `__post_init__()`, `test_resolve_secret_value()` |

**Signature:**
```python
def resolve_secret_value(value: str) -> str:
```

Eger value '${secret:some/path}' formatindaysa, SecretsManager'dan cozer.
Aksi takdirde ayni degeri doner.

**Calls:** `group()`, `match()`, `get_secrets_manager()`, `isinstance()`, `get_secret()`, `strip()`, `warning()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


## Class: `EnvSecretsManager`

Cevre degiskenlerinden okuyan fallback yoneticisi.

**Methods:** 1

### `EnvSecretsManager._fetch_secret()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 43–55 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_secret()` |

**Signature:**
```python
def _fetch_secret(self, key: str) -> str | None:
```

**Calls:** `getenv()`, `upper()`, `replace()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


## Class: `SecretsManager`

Sistem genelinde sirlari (secrets) yoneten temel sinif.

**Methods:** 3

### `SecretsManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 12–15 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, ttl_seconds: int = 3600):
```

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


### `SecretsManager.get_secret()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 17–32 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `resolve_secret_value()`, `test_env_secrets_manager()`, `test_vault_secrets_manager()`, `test_secrets_ttl_cache()` |

**Signature:**
```python
def get_secret(self, key: str) -> str | None:
```

Sifreyi getirir. TTL suresi dolmadiysa cache'den doner.

**Calls:** `time()`, `_fetch_secret()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


### `SecretsManager._fetch_secret()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 35–37 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_secret()` |

**Signature:**
```python
def _fetch_secret(self, key: str) -> str | None:
```

Alt siniflar bu metodu gercek kaynaktan okumak uzere implement etmelidir.

**Calls:** `RuntimeError()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


## Class: `VaultSecretsManager`

HashiCorp Vault mock entegrasyonu.

**Methods:** 2

### `VaultSecretsManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 61–65 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, vault_addr: str, token: str, ttl_seconds: int = 3600):
```

**Calls:** `super()`, `info()`, `__init__()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`


### `VaultSecretsManager._fetch_secret()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/secrets_manager.py` |
| **Line** | 67–76 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_secret()` |

**Signature:**
```python
def _fetch_secret(self, key: str) -> str | None:
```

Gercek Vault HTTP cagrisi yapilir. Test icin simule ediyoruz.

**Calls:** `debug()`, `get()`

**Imports:** `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `re`

