# test_event_driven.py
**Path:** `/home/gm/_rag_system_pro/tests/test_event_driven.py`
**Functions:** 2 | **Classes:** 0
**Chunks:** 2

---

## Imports

- `event_driven.EventDrivenPipeline`
- `outbox_cdc.OutboxEvent`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_fetch_document_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_event_driven.py` |
| **Line** | 8–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_fetch_document_text(mock_connect):
```

**Calls:** `hasattr()`, `MagicMock()`, `_fetch_document_text()`, `patch()`, `EventDrivenPipeline()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `event_driven.EventDrivenPipeline`, `outbox_cdc.OutboxEvent`


### `test_process_event_success()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_event_driven.py` |
| **Line** | 29–69 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_process_event_success(mock_connect, MockWAL, MockEmbedder, MockQM):
```

**Calls:** `MagicMock()`, `assert_called_once()`, `OutboxEvent()`, `patch()`, `process_event()`, `EventDrivenPipeline()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `event_driven.EventDrivenPipeline`, `outbox_cdc.OutboxEvent`

