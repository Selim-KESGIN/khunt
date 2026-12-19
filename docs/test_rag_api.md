# test_rag_api.py
**Path:** `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `rag_api_client.api.rag_api.RAGApi`
- `unittest`

## Class: `TestRAGApi`

RAGApi unit test stubs

**Methods:** 6

### `TestRAGApi.setUp()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py` |
| **Line** | 22–23 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUp(self) -> None:
```

**Calls:** `RAGApi()`

**Imports:** `unittest`, `rag_api_client.api.rag_api.RAGApi`


### `TestRAGApi.tearDown()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py` |
| **Line** | 25–26 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def tearDown(self) -> None:
```

**Imports:** `unittest`, `rag_api_client.api.rag_api.RAGApi`


### `TestRAGApi.test_feedback_endpoint_api_v1_feedback_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py` |
| **Line** | 28–33 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_feedback_endpoint_api_v1_feedback_post(self) -> None:
```

Test case for feedback_endpoint_api_v1_feedback_post

Kullanici Geri Bildirimi (Feedback)

**Imports:** `unittest`, `rag_api_client.api.rag_api.RAGApi`


### `TestRAGApi.test_rag_chat_endpoint_api_v1_rag_chat_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py` |
| **Line** | 35–40 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_chat_endpoint_api_v1_rag_chat_post(self) -> None:
```

Test case for rag_chat_endpoint_api_v1_rag_chat_post

Multi-turn RAG: sohbet baglami ile

**Imports:** `unittest`, `rag_api_client.api.rag_api.RAGApi`


### `TestRAGApi.test_rag_endpoint_api_v1_rag_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py` |
| **Line** | 42–47 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_endpoint_api_v1_rag_post(self) -> None:
```

Test case for rag_endpoint_api_v1_rag_post

RAG: Retrieve-Augmented Generation

**Imports:** `unittest`, `rag_api_client.api.rag_api.RAGApi`


### `TestRAGApi.test_rag_stream_endpoint_api_v1_rag_stream_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_rag_api.py` |
| **Line** | 49–54 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_stream_endpoint_api_v1_rag_stream_post(self) -> None:
```

Test case for rag_stream_endpoint_api_v1_rag_stream_post

Streaming RAG yanıtı (SSE)

**Imports:** `unittest`, `rag_api_client.api.rag_api.RAGApi`

