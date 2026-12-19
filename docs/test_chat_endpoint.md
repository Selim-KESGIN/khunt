# test_chat_endpoint.py
**Path:** `/home/gm/_rag_system_pro/tests/test_chat_endpoint.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `api.api.app`
- `api.api_dependencies.SessionManagerDependency`
- `api.api_dependencies.get_session_manager`
- `fastapi.testclient.TestClient`
- `pytest`
- `rag_chain.RAGResult`
- `session_manager.SessionManager`
- `time`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `client()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chat_endpoint.py` |
| **Line** | 11–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def client():
```

**Calls:** `TestClient()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `rag_chain.RAGResult`, `session_manager.SessionManager`, `api.api_dependencies.SessionManagerDependency`


### `mock_session_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chat_endpoint.py` |
| **Line** | 15–17 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_session_manager():
```

**Calls:** `SessionManager()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `rag_chain.RAGResult`, `session_manager.SessionManager`, `api.api_dependencies.SessionManagerDependency`


### `test_chat_session_storage_and_context()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chat_endpoint.py` |
| **Line** | 19–92 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def test_chat_session_storage_and_context(client, mock_session_manager):
```

Ayni session_id ile yapilan pes pese isteklerin baglami korudugunu test et.

**Calls:** `post()`, `MagicMock()`, `clear()`, `len()`, `add_turn()`, `get_turns()`, `RAGResult()`, `get_session()`, `json()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `rag_chain.RAGResult`, `session_manager.SessionManager`, `api.api_dependencies.SessionManagerDependency`


### `test_session_manager_ttl()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chat_endpoint.py` |
| **Line** | 94–112 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_session_manager_ttl():
```

SessionManager'in suresi dolan session'lari sildigini test et.

**Calls:** `active_sessions_count()`, `SessionManager()`, `cleanup_expired()`, `add_turn()`, `get_session()`, `sleep()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`, `rag_chain.RAGResult`, `session_manager.SessionManager`, `api.api_dependencies.SessionManagerDependency`

