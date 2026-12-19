# test_session_manager.py
**Path:** `/home/gm/_rag_system_pro/tests/test_session_manager.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `memory.session_manager.SemanticSessionManager`
- `pytest`
- `time`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_manager.py` |
| **Line** | 9–13 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.session_manager.SemanticSessionManager`


### `test_drift_trigger()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_manager.py` |
| **Line** | 15–20 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_drift_trigger():
```

**Calls:** `check_triggers()`, `SemanticSessionManager()`, `update_activity()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.session_manager.SemanticSessionManager`


### `test_user_reset()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_manager.py` |
| **Line** | 22–28 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_user_reset():
```

**Calls:** `check_triggers()`, `SemanticSessionManager()`, `update_activity()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.session_manager.SemanticSessionManager`


### `test_inactivity_timeout()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_manager.py` |
| **Line** | 30–36 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_inactivity_timeout():
```

**Calls:** `check_triggers()`, `sleep()`, `SemanticSessionManager()`, `update_activity()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.session_manager.SemanticSessionManager`


### `test_session_archive_and_summary()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_manager.py` |
| **Line** | 38–51 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_session_archive_and_summary(mock_llm):
```

**Calls:** `SemanticSessionManager()`, `update_activity()`, `archive_session()`, `len()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.session_manager.SemanticSessionManager`

