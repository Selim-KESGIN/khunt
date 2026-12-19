# test_session_archive.py
**Path:** `/home/gm/_rag_system_pro/tests/test_session_archive.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.episodic_memory.EpisodicMemory`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_archive.py` |
| **Line** | 8–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_archive_trigger()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_archive.py` |
| **Line** | 16–31 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_archive_trigger(mock_db):
```

**Calls:** `EpisodicMemory()`, `archive_session()`, `add_episodic_turn()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_restore_integrity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_session_archive.py` |
| **Line** | 33–58 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_restore_integrity(mock_db):
```

**Calls:** `len()`, `EpisodicMemory()`, `restore_session()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`

