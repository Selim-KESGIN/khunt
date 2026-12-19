# test_semantic_graph_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_semantic_graph_integration.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `memory.semantic_memory.Fact`
- `memory.semantic_memory.SemanticMemory`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_graph()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_graph_integration.py` |
| **Line** | 8–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_graph():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`


### `test_fact_to_graph()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_graph_integration.py` |
| **Line** | 14–33 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_fact_to_graph(mock_graph):
```

**Calls:** `Fact()`, `integrate_with_graph()`, `SemanticMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`


### `test_conflict_resolution()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_graph_integration.py` |
| **Line** | 35–47 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_conflict_resolution(mock_graph):
```

**Calls:** `Fact()`, `integrate_with_graph()`, `SemanticMemory()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`

