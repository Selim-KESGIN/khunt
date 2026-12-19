# test_rag_stream.py
**Path:** `/home/gm/_rag_system_pro/tests/test_rag_stream.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `api.api.app`
- `api.api_models.SearchRequest`
- `api.routes.search.rag_stream_endpoint`
- `asyncio`
- `fastapi.Request`
- `fastapi.testclient.TestClient`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `client()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_stream.py` |
| **Line** | 10–11 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def client():
```

**Calls:** `TestClient()`

**Imports:** `asyncio`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `api.api_models.SearchRequest`, `api.routes.search.rag_stream_endpoint`


### `test_sse_heartbeat_and_timeout()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_stream.py` |
| **Line** | 14–81 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
async def test_sse_heartbeat_and_timeout():
```

Test if heartbeat is yielded when generator is slow, and timeout works.

**Calls:** `mock_stream()`, `rag_stream_endpoint()`, `any()`, `MagicMock()`, `StopAsyncIteration()`, `SearchRequest()`, `sleep()`, `append()`, `TimeoutError()`, `patch()`

**Imports:** `asyncio`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `api.api_models.SearchRequest`, `api.routes.search.rag_stream_endpoint`


### `test_stream_metrics_recorded()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_stream.py` |
| **Line** | 84–115 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def test_stream_metrics_recorded():
```

Test if metrics are properly recorded during stream.

**Calls:** `mock_stream()`, `rag_stream_endpoint()`, `MagicMock()`, `SearchRequest()`, `append()`, `patch()`

**Imports:** `asyncio`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `api.api_models.SearchRequest`, `api.routes.search.rag_stream_endpoint`

