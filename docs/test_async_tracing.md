# test_async_tracing.py
**Path:** `/home/gm/_rag_system_pro/tests/test_async_tracing.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `unittest.mock.MagicMock`
- `unittest.mock.patch`
- `workers.celery_app.ingest_document_task`

## Functions

### `test_celery_task_tracing()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_tracing.py` |
| **Line** | 6–33 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_celery_task_tracing():
```

**Calls:** `assert_called_once_with()`, `MagicMock()`, `ingest_document_task()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `workers.celery_app.ingest_document_task`

