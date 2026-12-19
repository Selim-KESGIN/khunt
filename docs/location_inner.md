# location_inner.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `__future__.annotations`
- `json`
- `pprint`
- `pydantic.BaseModel`
- `pydantic.StrictInt`
- `pydantic.StrictStr`
- `pydantic.ValidationError`
- `pydantic.field_validator`
- `re`
- `typing.Any`
- `typing.Self`
- `typing.TYPE_CHECKING`

## Class: `LocationInner`

LocationInner

**Methods:** 7

### `LocationInner.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 46–54 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, *args, **kwargs) -> None:
```

**Calls:** `super()`, `len()`, `__init__()`, `ValueError()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`


### `LocationInner.actual_instance_must_validate_anyof()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 57–76 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def actual_instance_must_validate_anyof(cls, v):
```

**Calls:** `str()`, `ValueError()`, `join()`, `model_construct()`, `append()`, `field_validator()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`


### `LocationInner.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 79–80 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, obj: dict[str, Any]) -> Self:
```

**Calls:** `dumps()`, `from_json()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`


### `LocationInner.from_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 83–110 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `handle_websocket()`, `from_dict()` |

**Signature:**
```python
def from_json(cls, json_str: str) -> Self:
```

Returns the object represented by the json string

**Calls:** `loads()`, `str()`, `ValueError()`, `join()`, `model_construct()`, `append()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`


### `LocationInner.to_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 112–120 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_send_progress()`, `_send_complete()`, `_send_error()`, `_send_info()`, `_send_message()`, `to_json()` |

**Signature:**
```python
def to_json(self) -> str:
```

Returns the JSON representation of the actual instance

**Calls:** `dumps()`, `to_json()`, `callable()`, `hasattr()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`


### `LocationInner.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 122–130 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any] | int | str | None:
```

Returns the dict representation of the actual instance

**Calls:** `to_dict()`, `callable()`, `hasattr()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`


### `LocationInner.to_str()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/location_inner.py` |
| **Line** | 132–134 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_str(self) -> str:
```

Returns the string representation of the actual instance

**Calls:** `pformat()`, `model_dump()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.TYPE_CHECKING`, `typing.Any`, `typing.Self`, `pydantic.BaseModel`

