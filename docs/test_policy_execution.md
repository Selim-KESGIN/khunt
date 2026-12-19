# test_policy_execution.py
**Path:** `/home/gm/_rag_system_pro/tests/test_policy_execution.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `memory.procedural_memory.ProceduralMemory`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_policy_execution.py` |
| **Line** | 8–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.ProceduralMemory`


### `test_match_policy_by_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_policy_execution.py` |
| **Line** | 16–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_match_policy_by_query(mock_db):
```

**Calls:** `len()`, `ProceduralMemory()`, `execute_policies()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.ProceduralMemory`


### `test_match_policy_by_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_policy_execution.py` |
| **Line** | 29–40 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_match_policy_by_state(mock_db):
```

**Calls:** `len()`, `ProceduralMemory()`, `execute_policies()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.ProceduralMemory`


### `test_policy_chain_and_break()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_policy_execution.py` |
| **Line** | 42–53 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_policy_chain_and_break(mock_db):
```

**Calls:** `len()`, `ProceduralMemory()`, `execute_policies()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.ProceduralMemory`

