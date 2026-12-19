# test_memory_eviction.py
**Path:** `/home/gm/_rag_system_pro/tests/test_memory_eviction.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.ttl_eviction.MemoryEviction`
- `pytest`
- `time`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_memory_eviction.py` |
| **Line** | 9–15 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.ttl_eviction.MemoryEviction`


### `test_relevance_decay()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_memory_eviction.py` |
| **Line** | 17–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_relevance_decay(mock_db):
```

**Calls:** `approx()`, `MemoryEviction()`, `calculate_relevance()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.ttl_eviction.MemoryEviction`


### `test_garbage_collection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_memory_eviction.py` |
| **Line** | 29–52 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_garbage_collection(mock_db):
```

**Calls:** `time()`, `MemoryEviction()`, `len()`, `run_garbage_collection()`

**Imports:** `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.ttl_eviction.MemoryEviction`

