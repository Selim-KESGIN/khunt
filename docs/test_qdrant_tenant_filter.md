# test_qdrant_tenant_filter.py
**Path:** `/home/gm/_rag_system_pro/tests/test_qdrant_tenant_filter.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `pytest`
- `qdrant_manager.QdrantManager`
- `unittest.mock.patch`

## Functions

### `mock_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_qdrant_tenant_filter.py` |
| **Line** | 8–13 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_qdrant():
```

**Calls:** `QdrantManager()`, `patch()`

**Imports:** `unittest.mock.patch`, `pytest`, `qdrant_manager.QdrantManager`


### `test_qdrant_search_requires_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_qdrant_tenant_filter.py` |
| **Line** | 15–19 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_qdrant_search_requires_tenant(mock_qdrant):
```

Test that search raises ValueError when tenant_id is None.

**Calls:** `search()`, `raises()`

**Imports:** `unittest.mock.patch`, `pytest`, `qdrant_manager.QdrantManager`


### `test_qdrant_search_batch_requires_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_qdrant_tenant_filter.py` |
| **Line** | 21–25 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_qdrant_search_batch_requires_tenant(mock_qdrant):
```

Test that search_batch raises ValueError when tenant_id is None.

**Calls:** `raises()`, `search_batch()`

**Imports:** `unittest.mock.patch`, `pytest`, `qdrant_manager.QdrantManager`


### `test_qdrant_search_success_with_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_qdrant_tenant_filter.py` |
| **Line** | 27–35 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_qdrant_search_success_with_tenant(mock_qdrant):
```

Test that search succeeds when tenant_id is provided.

**Calls:** `search()`

**Imports:** `unittest.mock.patch`, `pytest`, `qdrant_manager.QdrantManager`

