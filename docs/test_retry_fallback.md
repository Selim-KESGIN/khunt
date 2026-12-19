# test_retry_fallback.py
**Path:** `/home/gm/_rag_system_pro/tests/test_retry_fallback.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `api.api.app`
- `fastapi.testclient.TestClient`
- `llm_service.LLMResponse`
- `llm_service.LLMService`
- `pytest`
- `unittest.mock.patch`

## Functions

### `client()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_retry_fallback.py` |
| **Line** | 10–11 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def client():
```

**Calls:** `TestClient()`

**Imports:** `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `llm_service.LLMService`, `llm_service.LLMResponse`


### `test_llm_service_tenacity_retry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_retry_fallback.py` |
| **Line** | 13–45 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_llm_service_tenacity_retry():
```

Tenacity ile LLM hatalarinda 3 defa otomatik deneme yapildigini test et.

**Calls:** `Exception()`, `LLMResponse()`, `generate()`, `LLMService()`, `object()`, `patch()`

**Imports:** `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `llm_service.LLMService`, `llm_service.LLMResponse`


### `test_clarification_suggestions_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_retry_fallback.py` |
| **Line** | 47–73 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_clarification_suggestions_endpoint(client):
```

Kisa sorgularda ClarificationNeeded ve Suggestions endpointini test et.

**Calls:** `post()`, `len()`, `json()`, `patch()`

**Imports:** `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `llm_service.LLMService`, `llm_service.LLMResponse`

