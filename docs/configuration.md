# configuration.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py`
**Functions:** 0 | **Classes:** 4
**Chunks:** 24

---

## Imports

- `copy`
- `http.client`
- `logging`
- `logging.FileHandler`
- `multiprocessing`
- `sys`
- `typing.Any`
- `typing.ClassVar`
- `typing.Literal`
- `typing.NotRequired`
- `typing.Self`
- `typing.TypedDict`
- `urllib3`

## Class: `AuthSettings`

**Methods:** 0

## Class: `Configuration`

This class contains various settings of the API client.

:param host: Base url.
:param ignore_operation_servers
  Boolean to ignore operation servers for the API client.
  Config will use `host` as the base url regardless of the operation servers.
:param api_key: Dict to store API key(s).
  Each entry in the dict specifies an API key.
  The dict key is the name of the security scheme in the OAS specification.
  The dict value is the API key secret.
:param api_key_prefix: Dict to store API prefix

**Methods:** 20

### `Configuration.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 176–330 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

Constructor

**Calls:** `getLogger()`, `cpu_count()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.__deepcopy__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 332–344 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def __deepcopy__(self, memo:  dict[int, Any]) -> Self:
```

**Calls:** `__new__()`, `deepcopy()`, `items()`, `setattr()`, `id()`, `copy()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.__setattr__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 346–347 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__setattr__()` |

**Signature:**
```python
def __setattr__(self, name: str, value: Any) -> None:
```

**Calls:** `__setattr__()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.set_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 350–358 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def set_default(cls, default: Self | None) -> None:
```

Set default instance of configuration.

It stores default configuration, which can be
returned by get_default_copy method.

:param default: object of Configuration

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.get_default_copy()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 361–368 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def get_default_copy(cls) -> Self:
```

Deprecated. Please use `get_default` instead.

Deprecated. Please use `get_default` instead.

:return: The configuration object.

**Calls:** `get_default()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.get_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 371–382 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_default_copy()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def get_default(cls) -> Self:
```

Return the default configuration.

This method returns newly created, based on default constructor,
object of Configuration class or returns a copy of default
configuration.

:return: The configuration object.

**Calls:** `cls()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.logger_file()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 385–394 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def logger_file(self) -> str | None:
```

The logger file.

If the logger_file is None, then add stream handler and remove file
handler. Otherwise, add file handler and remove stream handler.

:param value: The logger_file path.
:type: str

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.logger_file()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 397–413 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def logger_file(self, value: str | None) -> None:
```

The logger file.

If the logger_file is None, then add stream handler and remove file
handler. Otherwise, add file handler and remove stream handler.

:param value: The logger_file path.
:type: str

**Calls:** `addHandler()`, `setFormatter()`, `FileHandler()`, `items()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.debug()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 416–422 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_fetch_secret()`, `allow_ingest()`, `__post_init__()`, `_process_single_doc()`, `record_search()`, `_get_popular_suggestions()`, `_get_document_suggestions()`, `get_suggestions()` |

**Signature:**
```python
def debug(self) -> bool:
```

Debug status

:param value: The debug status, True or False.
:type: bool

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.debug()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 425–444 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_fetch_secret()`, `allow_ingest()`, `__post_init__()`, `_process_single_doc()`, `record_search()`, `_get_popular_suggestions()`, `_get_document_suggestions()`, `get_suggestions()` |

**Signature:**
```python
def debug(self, value: bool) -> None:
```

Debug status

:param value: The debug status, True or False.
:type: bool

**Calls:** `items()`, `setLevel()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.logger_format()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 447–455 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def logger_format(self) -> str:
```

The logger format.

The logger_formatter will be updated when sets logger_format.

:param value: The format string.
:type: str

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.logger_format()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 458–467 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def logger_format(self, value: str) -> None:
```

The logger format.

The logger_formatter will be updated when sets logger_format.

:param value: The format string.
:type: str

**Calls:** `Formatter()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.get_api_key_with_prefix()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 469–486 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def get_api_key_with_prefix(self, identifier: str, alias: str | None=None) -> str | None:
```

Gets API key (with prefix if set).

:param identifier: The identifier of apiKey.
:param alias: The alternative identifier of apiKey.
:return: The token for api key authentication.

**Calls:** `refresh_api_key_hook()`, `get()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.get_basic_auth_token()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 488–502 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def get_basic_auth_token(self) -> str | None:
```

Gets HTTP basic authentication header (string).

:return: The token for basic HTTP authentication.

**Calls:** `make_headers()`, `get()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.auth_settings()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 504–510 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `update_params_for_auth()` |

**Signature:**
```python
def auth_settings(self)-> AuthSettings:
```

Gets Auth Settings dict for api client.

:return: The Auth Settings information dict.

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.to_debug_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 512–521 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_debug_report(self) -> str:
```

Gets the essential information for debugging.

:return: The report for debugging.

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.get_host_settings()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 523–533 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_host_from_settings()` |

**Signature:**
```python
def get_host_settings(self) -> list[HostSetting]:
```

Gets an array of host settings

:return: An array of host settings

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.get_host_from_settings()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 535–578 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `host()` |

**Signature:**
```python
def get_host_from_settings(
```

Gets host URL based on the index and variables
:param index: array index of the host settings
:param variables: hash of variable and the corresponding value
:param servers: an array of host settings or None
:return: URL based on host settings

**Calls:** `get_host_settings()`, `ValueError()`, `get()`, `items()`, `replace()`, `len()`, `format()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.host()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 581–583 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def host(self) -> str:
```

Return generated host.

**Calls:** `get_host_from_settings()`

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


### `Configuration.host()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/configuration.py` |
| **Line** | 586–589 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def host(self, value: str) -> None:
```

Fix base path.

**Imports:** `copy`, `http.client`, `logging`, `multiprocessing`, `sys`, `logging.FileHandler`, `typing.Any`, `typing.ClassVar`


## Class: `HostSetting`

**Methods:** 0

## Class: `HostSettingVariable`

**Methods:** 0
