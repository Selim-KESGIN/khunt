# test_episodic_memory.py
**Path:** `/home/gm/_rag_system_pro/tests/test_episodic_memory.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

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
| **File** | `/home/gm/_rag_system_pro/tests/test_episodic_memory.py` |
| **Line** | 8–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_add_turn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_episodic_memory.py` |
| **Line** | 16–21 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_add_turn(mock_db):
```

**Calls:** `len()`, `EpisodicMemory()`, `add_episodic_turn()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_max_turns_limit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_episodic_memory.py` |
| **Line** | 23–31 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_max_turns_limit(mock_db):
```

**Calls:** `len()`, `EpisodicMemory()`, `add_episodic_turn()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_topic_hash_calculation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_episodic_memory.py` |
| **Line** | 33–40 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_topic_hash_calculation(mock_db):
```

**Calls:** `EpisodicMemory()`, `_calculate_topic_hash()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`


### `test_feedback_record()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_episodic_memory.py` |
| **Line** | 42–45 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_feedback_record(mock_db):
```

**Calls:** `EpisodicMemory()`, `add_episodic_turn()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.episodic_memory.EpisodicMemory`

