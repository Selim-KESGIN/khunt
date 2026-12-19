# test_hnsw_tuning.py
**Path:** `/home/gm/_rag_system_pro/tests/test_hnsw_tuning.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `qdrant_client.models.HnswConfigDiff`
- `qdrant_manager.QdrantManager`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_hnsw_tuning_parameters()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hnsw_tuning.py` |
| **Line** | 8–22 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_hnsw_tuning_parameters(mock_client_class):
```

Test that HNSW parameters are correctly set for Legal Domain optimizations.

**Calls:** `get()`, `QdrantManager()`, `create_collection()`, `MagicMock()`, `isinstance()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `qdrant_client.models.HnswConfigDiff`, `qdrant_manager.QdrantManager`


### `test_search_ef_search_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hnsw_tuning.py` |
| **Line** | 25–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_ef_search_default(mock_client_class):
```

Test that search uses ef_search=200 by default.

**Calls:** `get()`, `QdrantManager()`, `MagicMock()`, `search()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `qdrant_client.models.HnswConfigDiff`, `qdrant_manager.QdrantManager`

