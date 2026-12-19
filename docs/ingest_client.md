# ingest_client.py
**Path:** `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/ingest_client.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `client.RAGCoreClient`
- `typing.Any`

## Class: `IngestClient`

Client for RAG Document Ingestion operations.

**Methods:** 3

### `IngestClient.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/ingest_client.py` |
| **Line** | 9–10 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, core: RAGCoreClient):
```

**Imports:** `typing.Any`, `client.RAGCoreClient`


### `IngestClient.ingest_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/ingest_client.py` |
| **Line** | 12–16 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_sdk_ingest()` |

**Signature:**
```python
def ingest_document(self, text: str, metadata: dict[str, Any]) -> dict[str, Any]:
```

Ingest a single document (sync).

**Calls:** `post()`, `_handle_response()`

**Imports:** `typing.Any`, `client.RAGCoreClient`


### `IngestClient.aingest_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/sdk/rag_pipeline_sdk/ingest_client.py` |
| **Line** | 18–22 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
async def aingest_document(self, text: str, metadata: dict[str, Any]) -> dict[str, Any]:
```

Ingest a single document (async).

**Calls:** `post()`, `_handle_response()`

**Imports:** `typing.Any`, `client.RAGCoreClient`

