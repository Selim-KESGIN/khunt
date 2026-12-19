# test_procedural_memory.py
**Path:** `/home/gm/_rag_system_pro/tests/test_procedural_memory.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.procedural_memory.Policy`
- `memory.procedural_memory.ProceduralMemory`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_procedural_memory.py` |
| **Line** | 8–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.Policy`, `memory.procedural_memory.ProceduralMemory`


### `test_add_policy()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_procedural_memory.py` |
| **Line** | 16–35 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_add_policy(mock_db):
```

**Calls:** `add_policy()`, `Policy()`, `ProceduralMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.Policy`, `memory.procedural_memory.ProceduralMemory`


### `test_policy_priority_and_version()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_procedural_memory.py` |
| **Line** | 37–50 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_policy_priority_and_version(mock_db):
```

**Calls:** `len()`, `get_active_policies()`, `ProceduralMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.procedural_memory.Policy`, `memory.procedural_memory.ProceduralMemory`

