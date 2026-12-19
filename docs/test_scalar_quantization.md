# test_scalar_quantization.py
**Path:** `/home/gm/_rag_system_pro/tests/test_scalar_quantization.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `config.get_config`
- `qdrant_client.models.ScalarQuantization`
- `qdrant_client.models.ScalarType`
- `qdrant_manager.QdrantManager`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_scalar_quantization_enabled_by_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scalar_quantization.py` |
| **Line** | 9–29 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_scalar_quantization_enabled_by_default(mock_client_class):
```

Test that Scalar (INT8) quantization is configured correctly by default.

**Calls:** `get()`, `create_collection()`, `QdrantManager()`, `MagicMock()`, `get_config()`, `isinstance()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `config.get_config`, `qdrant_client.models.ScalarQuantization`, `qdrant_client.models.ScalarType`, `qdrant_manager.QdrantManager`

