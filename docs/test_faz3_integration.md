# test_faz3_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_faz3_integration.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `event_driven.EventDrivenPipeline`
- `event_driven.IngestionResult`
- `outbox_cdc.OutboxEvent`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_end_to_end_ingestion()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz3_integration.py` |
| **Line** | 10–60 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_end_to_end_ingestion(mock_connect, MockEmbedder, MockQM):
```

**Calls:** `patch()`, `MagicMock()`, `isinstance()`, `OutboxEvent()`, `publish_document_event()`, `process_event()`, `EventDrivenPipeline()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `event_driven.EventDrivenPipeline`, `event_driven.IngestionResult`, `outbox_cdc.OutboxEvent`

