# test_dlq_v2_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_dlq_v2_integration.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `datetime.UTC`
- `datetime.datetime`
- `dlq_v2.DLQManagerV2`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_dlq_integration()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2_integration.py` |
| **Line** | 8–45 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_dlq_integration(mock_connect):
```

**Calls:** `mark_resolved()`, `MagicMock()`, `get_retryable()`, `now()`, `len()`, `DLQManagerV2()`, `patch()`, `record_failure()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`

