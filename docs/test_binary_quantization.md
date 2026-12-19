# test_binary_quantization.py
**Path:** `/home/gm/_rag_system_pro/tests/test_binary_quantization.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `config.get_config`
- `qdrant_client.models.BinaryQuantization`
- `qdrant_manager.QdrantManager`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_binary_quantization_enabled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_binary_quantization.py` |
| **Line** | 9–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_binary_quantization_enabled(mock_client_class):
```

Test that Binary quantization is used when config allows it.

**Calls:** `get()`, `create_collection()`, `QdrantManager()`, `MagicMock()`, `get_config()`, `isinstance()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `config.get_config`, `qdrant_client.models.BinaryQuantization`, `qdrant_manager.QdrantManager`

