# test_semantic_memory.py
**Path:** `/home/gm/_rag_system_pro/tests/test_semantic_memory.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `memory.semantic_memory.SemanticMemory`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_memory.py` |
| **Line** | 8–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.SemanticMemory`


### `test_add_fact()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_memory.py` |
| **Line** | 16–26 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_add_fact(mock_db):
```

**Calls:** `add_fact()`, `SemanticMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.SemanticMemory`


### `test_query_facts()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_memory.py` |
| **Line** | 28–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_facts(mock_db):
```

**Calls:** `query_facts()`, `len()`, `SemanticMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.SemanticMemory`


### `test_fact_deduplication()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_memory.py` |
| **Line** | 41–49 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_fact_deduplication(mock_db):
```

**Calls:** `add_fact()`, `SemanticMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.SemanticMemory`

