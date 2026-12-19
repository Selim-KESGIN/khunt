# search_request.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_request.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `__future__.annotations`
- `json`
- `pprint`
- `pydantic.BaseModel`
- `pydantic.ConfigDict`
- `pydantic.Field`
- `pydantic.StrictBool`
- `pydantic.StrictStr`
- `pydantic_core.to_jsonable_python`
- `re`
- `typing.Annotated`
- `typing.Any`
- `typing.ClassVar`
- `typing.Self`

## Class: `SearchRequest`

Arama istegi modeli.  Attributes:     query: Arama sorgusu (1-1000 karakter).     doc_types: Dokuman tipi filtresi; None ise tumu.     top_k: Donulecek sonuc sayisi (1-100).     tenant_id: Tenant filtresi (opsiyonel).     use_reranker: Cross-encoder rerank aktif mi.     include_scores: Tum skorlari don (BM25, vector, RRF, rerank).  Security:     query alani strip edilir; SQL injection riski yoktur     (parameterized queries kullanilir).

**Methods:** 5

### `SearchRequest.to_str()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_request.py` |
| **Line** | 45–47 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_str(self) -> str:
```

Returns the string representation of the model using alias

**Calls:** `pformat()`, `model_dump()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `SearchRequest.to_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_request.py` |
| **Line** | 49–51 |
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


### `SearchRequest.from_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_request.py` |
| **Line** | 54–56 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `from_dict()` |

**Signature:**
```python
def from_json(cls, json_str: str) -> Self | None:
```

Create an instance of SearchRequest from a JSON string

**Calls:** `loads()`, `from_dict()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `SearchRequest.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_request.py` |
| **Line** | 58–86 |
| **Type** | method |
| **Complexity** | 5  |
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


### `SearchRequest.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_request.py` |
| **Line** | 89–105 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, obj: dict[str, Any] | None) -> Self | None:
```

Create an instance of SearchRequest from a dict

**Calls:** `isinstance()`, `get()`, `model_validate()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`

