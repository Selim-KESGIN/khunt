# rag_response.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/rag_response.py`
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
- `pydantic.StrictFloat`
- `pydantic.StrictInt`
- `pydantic.StrictStr`
- `pydantic_core.to_jsonable_python`
- `rag_api_client.models.rag_source_item.RAGSourceItem`
- `re`
- `typing.Any`
- `typing.ClassVar`
- `typing.Self`

## Class: `RAGResponse`

RAG (Retrieve-Augmented Generation) yanıtı.  LLM'in kaynaklandırılmış yanıtı + kullanılan kaynaklar.  Attributes:     answer: LLM'in yanıtı (kaynak atıfları içerir).     sources: Kullanılan kaynaklar (doc_id, section_path, legal_refs).     query: Orijinal kullanıcı sorgusu.     total_chunks: Kullanılan chunk sayısı.     elapsed_ms: Toplam geçen süre.

**Methods:** 5

### `RAGResponse.to_str()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/rag_response.py` |
| **Line** | 48–50 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_str(self) -> str:
```

Returns the string representation of the model using alias

**Calls:** `pformat()`, `model_dump()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Any`, `typing.ClassVar`, `typing.Self`, `pydantic.BaseModel`


### `RAGResponse.to_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/rag_response.py` |
| **Line** | 52–54 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_send_progress()`, `_send_complete()`, `_send_error()`, `_send_info()`, `_send_message()`, `to_json()` |

**Signature:**
```python
def to_json(self) -> str:
```

Returns the JSON representation of the model using alias

**Calls:** `dumps()`, `to_dict()`, `to_jsonable_python()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Any`, `typing.ClassVar`, `typing.Self`, `pydantic.BaseModel`


### `RAGResponse.from_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/rag_response.py` |
| **Line** | 57–59 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `from_dict()` |

**Signature:**
```python
def from_json(cls, json_str: str) -> Self | None:
```

Create an instance of RAGResponse from a JSON string

**Calls:** `loads()`, `from_dict()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Any`, `typing.ClassVar`, `typing.Self`, `pydantic.BaseModel`


### `RAGResponse.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/rag_response.py` |
| **Line** | 61–91 |
| **Type** | method |
| **Complexity** | 6  |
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

**Calls:** `append()`, `to_dict()`, `model_dump()`, `set()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Any`, `typing.ClassVar`, `typing.Self`, `pydantic.BaseModel`


### `RAGResponse.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/rag_response.py` |
| **Line** | 94–111 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, obj: dict[str, Any] | None) -> Self | None:
```

Create an instance of RAGResponse from a dict

**Calls:** `isinstance()`, `from_dict()`, `get()`, `model_validate()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Any`, `typing.ClassVar`, `typing.Self`, `pydantic.BaseModel`

