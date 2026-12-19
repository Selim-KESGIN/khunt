# search_result_item.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_result_item.py`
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
- `pydantic.StrictStr`
- `pydantic_core.to_jsonable_python`
- `re`
- `typing.Annotated`
- `typing.Any`
- `typing.ClassVar`
- `typing.Self`

## Class: `SearchResultItem`

Tek arama sonucu modeli.  Attributes:     doc_type: Dokuman tipi (kanun/yonetmelik).     title: Dokuman basligi.     section_path: Hiyerarsik yol.     text: Chunk metni (kisaltilmis).     final_score: Nihai skor (0-1).     rrf_score: RRF birlestirme skoru.     rerank_score: Cross-encoder skoru.     bm25_score: BM25 FTS skoru.     vector_score: Vektor benzerlik skoru.     legal_refs: Hukuki atiflar.     chunk_id: Qdrant nokta ID.

**Methods:** 5

### `SearchResultItem.to_str()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_result_item.py` |
| **Line** | 50–52 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_str(self) -> str:
```

Returns the string representation of the model using alias

**Calls:** `pformat()`, `model_dump()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `SearchResultItem.to_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_result_item.py` |
| **Line** | 54–56 |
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


### `SearchResultItem.from_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_result_item.py` |
| **Line** | 59–61 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_websocket()`, `from_dict()` |

**Signature:**
```python
def from_json(cls, json_str: str) -> Self | None:
```

Create an instance of SearchResultItem from a JSON string

**Calls:** `loads()`, `from_dict()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`


### `SearchResultItem.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_result_item.py` |
| **Line** | 63–81 |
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


### `SearchResultItem.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/models/search_result_item.py` |
| **Line** | 84–105 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, obj: dict[str, Any] | None) -> Self | None:
```

Create an instance of SearchResultItem from a dict

**Calls:** `isinstance()`, `get()`, `model_validate()`

**Imports:** `__future__.annotations`, `json`, `pprint`, `re`, `typing.Annotated`, `typing.Any`, `typing.ClassVar`, `typing.Self`

