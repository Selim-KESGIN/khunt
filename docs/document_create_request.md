# document_create_request.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `__future__.annotations`
- `json`
- `pprint`
- `pydantic.BaseModel`
- `pydantic.ConfigDict`
- `pydantic.Field`
- `pydantic.field_validator`
- `pydantic_core.to_jsonable_python`
- `re`
- `typing.Annotated`
- `typing.Any`
- `typing.ClassVar`
- `typing.Self`

## Class: `DocumentCreateRequest`

Dokuman olusturma istegi.  Attributes:     mevzuat_adi: Mevzuat adi.     metin: Dokuman metni.     kategori: Kategori.     ad: Kisa ad.     doc_type: Dokuman tipi (kanun/yonetmelik).  Security:     metin alani max 10MB ile sinirlidir.

**Methods:** 6

### `DocumentCreateRequest.doc_type_validate_regular_expression()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py` |
| **Line** | 37–44 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def doc_type_validate_regular_expression(cls, value):
```

Validates the regular expression

**Calls:** `str()`, `ValueError()`, `match()`, `isinstance()`, `field_validator()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `DocumentCreateRequest.to_str()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py` |
| **Line** | 54–56 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_str(self) -> str:
```

Returns the string representation of the model using alias

**Calls:** `pformat()`, `model_dump()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `DocumentCreateRequest.to_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py` |
| **Line** | 58–60 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_send_progress()`, `_send_complete()`, `_send_error()`, `_send_info()`, `_send_message()`, `to_json()` |

**Signature:**
```python
def to_json(self) -> str:
```

Returns the JSON representation of the model using alias

**Calls:** `dumps()`, `to_dict()`, `to_jsonable_python()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `DocumentCreateRequest.from_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py` |
| **Line** | 63–65 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `from_dict()` |

**Signature:**
```python
def from_json(cls, json_str: str) -> Self | None:
```

Create an instance of DocumentCreateRequest from a JSON string

**Calls:** `loads()`, `from_dict()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `DocumentCreateRequest.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py` |
| **Line** | 67–85 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

Return the dictionary representation of the model using alias.

This has the following differences from calling pydantic's
`self.model_dump(by_alias=True)`:

* `None` is only added to the output dict for nullable fields that
  were set at model initialization. Other fields with value `None`
  are ignored.

**Calls:** `model_dump()`, `set()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `DocumentCreateRequest.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/document_create_request.py` |
| **Line** | 88–103 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, obj: dict[str, Any] | None) -> Self | None:
```

Create an instance of DocumentCreateRequest from a dict

**Calls:** `isinstance()`, `get()`, `model_validate()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`

