# rag_client.py
**Path:** `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/rag_client.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `client.RAGCoreClient`
- `typing.Any`

## Class: `RAGClient`

Client for RAG Search operations.

**Methods:** 3

### `RAGClient.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/rag_client.py` |
| **Line** | 9–10 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, core: RAGCoreClient):
```

**Imports:** `typing.Any`, `client.RAGCoreClient`


### `RAGClient.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/rag_client.py` |
| **Line** | 12–19 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(self, query: str, top_k: int = 5, doc_types: list[str] | None = None) -> dict[str, Any]:
```

Perform a hybrid search (sync).

**Calls:** `post()`, `_handle_response()`

**Imports:** `typing.Any`, `client.RAGCoreClient`


### `RAGClient.asearch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/rag_client.py` |
| **Line** | 21–28 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_sdk_async_search()` |

**Signature:**
```python
async def asearch(self, query: str, top_k: int = 5, doc_types: list[str] | None = None) -> dict[str, Any]:
```

Perform a hybrid search (async).

**Calls:** `post()`, `_handle_response()`

**Imports:** `typing.Any`, `client.RAGCoreClient`

