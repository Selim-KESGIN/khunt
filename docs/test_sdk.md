# test_sdk.py
**Path:** `/home/gm/_rag_system_pro/tests/test_sdk.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `httpx`
- `pytest`
- `respx`
- `sdk.rag_pipeline_sdk.RAGPipelineSDK`

## Functions

### `test_sdk_sync_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_sdk.py` |
| **Line** | 8–20 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_sdk_sync_search():
```

Test the synchronous SDK search client.

**Calls:** `post()`, `len()`, `mock()`, `Response()`, `search()`, `RAGPipelineSDK()`

**Imports:** `httpx`, `pytest`, `respx`, `sdk.rag_pipeline_sdk.RAGPipelineSDK`


### `test_sdk_async_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_sdk.py` |
| **Line** | 24–34 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_sdk_async_search():
```

Test the asynchronous SDK search client.

**Calls:** `post()`, `mock()`, `Response()`, `asearch()`, `RAGPipelineSDK()`

**Imports:** `httpx`, `pytest`, `respx`, `sdk.rag_pipeline_sdk.RAGPipelineSDK`


### `test_sdk_ingest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_sdk.py` |
| **Line** | 37–47 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_sdk_ingest():
```

Test the SDK ingestion client.

**Calls:** `post()`, `ingest_document()`, `mock()`, `Response()`, `RAGPipelineSDK()`

**Imports:** `httpx`, `pytest`, `respx`, `sdk.rag_pipeline_sdk.RAGPipelineSDK`

