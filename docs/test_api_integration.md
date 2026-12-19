# test_api_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_api_integration.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 24

---

## Imports

- `ast`
- `glob`
- `os`
- `unittest`

## Functions

### `_read()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 14–16 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_search_endpoint_exists()`, `test_rag_endpoint_exists()`, `test_rag_chat_endpoint_exists()`, `test_rag_stream_endpoint_exists()`, `test_health_endpoint_exists()`, `test_metrics_prometheus_endpoint_exists()`, `test_documents_crud_endpoints()`, `test_ingest_endpoint_exists()` |

**Signature:**
```python
def _read(path: str) -> str:
```

**Calls:** `open()`, `read()`, `join()`

**Imports:** `ast`, `os`, `unittest`, `glob`


## Class: `TestAPIIntegration`

API endpoint imza ve model testleri.

**Methods:** 22

### `TestAPIIntegration.setUp()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 22–32 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def setUp(self):
```

**Calls:** `_read()`, `read()`, `join()`, `open()`, `glob()`, `parse()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_search_post_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 38–40 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_post_endpoint(self):
```

POST /search endpoint'i @app.post ile tanimli.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_rag_post_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 42–44 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_post_endpoint(self):
```

POST /rag endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_rag_chat_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 46–48 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_chat_endpoint(self):
```

POST /rag/chat endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_rag_stream_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 50–52 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_stream_endpoint(self):
```

POST /rag/stream endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_documents_get_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 54–56 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_get_endpoint(self):
```

GET /documents endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_documents_post_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 58–62 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_post_endpoint(self):
```

POST /documents endpoint'i var.

**Calls:** `count()`, `assertGreaterEqual()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_document_id_get_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 64–66 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_document_id_get_endpoint(self):
```

GET /documents/{id} endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_document_id_delete_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 68–70 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_document_id_delete_endpoint(self):
```

DELETE /documents/{id} endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_ingest_post_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 72–74 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_ingest_post_endpoint(self):
```

POST /ingest endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_ingest_status_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 76–78 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_ingest_status_endpoint(self):
```

GET /ingest/status endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_health_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 80–82 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_endpoint(self):
```

GET /health endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_metrics_prometheus_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 84–86 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_metrics_prometheus_endpoint(self):
```

GET /metrics/prometheus endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_search_suggestions_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 88–90 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_suggestions_endpoint(self):
```

GET /search/suggestions endpoint'i var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_dlq_retry_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 92–93 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_dlq_retry_endpoint(self):
```

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_search_request_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 99–101 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_request_model(self):
```

SearchRequest modeli var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_rag_request_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 103–104 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_request_model(self):
```

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_rag_response_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 106–108 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_response_model(self):
```

RAGResponse modeli var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_rag_source_item_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 110–112 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_source_item_model(self):
```

RAGSourceItem modeli var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_create_document_request_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 114–116 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_create_document_request_model(self):
```

DocumentCreateRequest modeli var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_document_response_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 118–120 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_document_response_model(self):
```

DocumentResponse modeli var.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestAPIIntegration.test_health_checks_components()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_integration.py` |
| **Line** | 126–127 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_checks_components(self):
```

**Imports:** `ast`, `os`, `unittest`, `glob`

