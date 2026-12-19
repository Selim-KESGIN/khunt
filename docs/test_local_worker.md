# test_local_worker.py
**Path:** `/home/gm/_rag_system_pro/tests/test_local_worker.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `event_driven.EventDrivenPipeline`
- `event_driven.LocalEventWorker`
- `outbox_cdc.OutboxEvent`
- `threading`
- `time`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_local_worker_stop()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_local_worker.py` |
| **Line** | 10–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_local_worker_stop(mock_poll):
```

**Calls:** `Thread()`, `stop()`, `join()`, `MagicMock()`, `start()`, `sleep()`, `OutboxEvent()`, `LocalEventWorker()`, `patch()`

**Imports:** `threading`, `time`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `event_driven.EventDrivenPipeline`, `event_driven.LocalEventWorker`, `outbox_cdc.OutboxEvent`

