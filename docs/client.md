# client.py
**Path:** `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/client.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `httpx`
- `typing.Any`

## Class: `RAGCoreClient`

Core SDK Client for RAG Pipeline API.

**Methods:** 4

### `RAGCoreClient.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/client.py` |
| **Line** | 9–19 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, base_url: str = "http://localhost:8000", api_key: str | None = None, token: str | None = None):
```

**Calls:** `AsyncClient()`, `Client()`, `rstrip()`

**Imports:** `typing.Any`, `httpx`


### `RAGCoreClient.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/client.py` |
| **Line** | 21–23 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self):
```

Close connections.

**Calls:** `close()`

**Imports:** `typing.Any`, `httpx`


### `RAGCoreClient.aclose()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/client.py` |
| **Line** | 25–27 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `aclose()`, `__aexit__()`, `aclose()` |

**Signature:**
```python
async def aclose(self):
```

Close async connections.

**Calls:** `aclose()`

**Imports:** `typing.Any`, `httpx`


### `RAGCoreClient._handle_response()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/client.py` |
| **Line** | 29–32 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `ingest_document()`, `aingest_document()`, `search()`, `asearch()` |

**Signature:**
```python
def _handle_response(self, response: httpx.Response) -> dict[str, Any]:
```

**Calls:** `Exception()`, `json()`

**Imports:** `typing.Any`, `httpx`

