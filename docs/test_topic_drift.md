# test_topic_drift.py
**Path:** `/home/gm/_rag_system_pro/tests/test_topic_drift.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.episodic_memory.EpisodicMemory`
- `pytest`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_topic_drift.py` |
| **Line** | 8–10 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `patch()`

**Imports:** `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_semantic_drift()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_topic_drift.py` |
| **Line** | 12–18 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_semantic_drift(mock_db):
```

**Calls:** `detect_topic_drift()`, `EpisodicMemory()`, `add_episodic_turn()`

**Imports:** `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_no_drift()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_topic_drift.py` |
| **Line** | 20–26 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_no_drift(mock_db):
```

**Calls:** `detect_topic_drift()`, `EpisodicMemory()`, `add_episodic_turn()`

**Imports:** `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`

