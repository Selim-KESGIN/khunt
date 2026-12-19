# celery_app.py
**Path:** `/home/gm/_rag_system_pro/workers/celery_app.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `backpressure.BackpressureManager`
- `celery.Celery`
- `celery.signals.task_failure`
- `celery.signals.task_success`
- `dlq_v2.DLQManagerV2`
- `event_driven.EventDrivenPipeline`
- `logging`
- `observability.tracing.extract_trace_context`
- `observability.tracing.get_tracer`
- `opentelemetry.context`
- `os`
- `reconciliation.ReconciliationWorker`
- `time`
- `typing.Any`

## Functions

### `ingest_document_task()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/workers/celery_app.py` |
| **Line** | 60–118 |
| **Type** | function |
| **Complexity** | 12 ⚠️ |
| **Called by** | `test_celery_task_tracing()`, `ingest_batch_task()`, `dlq_retry_task()` |

**Signature:**
```python
def ingest_document_task(
```

Tek dokumani ingestion pipeline'dan gecir.

**Calls:** `allow_ingest()`, `task()`, `str()`, `error()`, `detach()`, `BackpressureManager()`, `max()`, `publish_document_event()`, `process_event()`, `EventDrivenPipeline()`

**Imports:** `logging`, `os`, `typing.Any`, `celery.Celery`, `celery.signals.task_failure`, `celery.signals.task_success`, `backpressure.BackpressureManager`, `event_driven.EventDrivenPipeline`


### `ingest_batch_task()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/workers/celery_app.py` |
| **Line** | 122–140 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def ingest_batch_task(
```

Batch dokuman ingestion.

**Calls:** `task()`, `str()`, `get()`, `ingest_document_task()`, `len()`, `append()`

**Imports:** `logging`, `os`, `typing.Any`, `celery.Celery`, `celery.signals.task_failure`, `celery.signals.task_success`, `backpressure.BackpressureManager`, `event_driven.EventDrivenPipeline`


### `reconciliation_task()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/workers/celery_app.py` |
| **Line** | 144–151 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def reconciliation_task(
```

Scheduled reconciliation task.

**Calls:** `task()`, `run()`, `ReconciliationWorker()`

**Imports:** `logging`, `os`, `typing.Any`, `celery.Celery`, `celery.signals.task_failure`, `celery.signals.task_success`, `backpressure.BackpressureManager`, `event_driven.EventDrivenPipeline`


### `dlq_retry_task()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/workers/celery_app.py` |
| **Line** | 155–174 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def dlq_retry_task(self) -> dict[str, Any]:
```

DLQ retry task.

**Calls:** `task()`, `get()`, `mark_resolved()`, `error()`, `ingest_document_task()`, `get_retryable()`, `mark_retrying()`, `len()`, `DLQManagerV2()`

**Imports:** `logging`, `os`, `typing.Any`, `celery.Celery`, `celery.signals.task_failure`, `celery.signals.task_success`, `backpressure.BackpressureManager`, `event_driven.EventDrivenPipeline`

