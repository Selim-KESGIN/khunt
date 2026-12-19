# test_tracing.py
**Path:** `/home/gm/_rag_system_pro/tests/test_tracing.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `observability.tracing.extract_trace_context`
- `observability.tracing.inject_trace_context`
- `opentelemetry.context`
- `opentelemetry.sdk.resources.Resource`
- `opentelemetry.sdk.trace.TracerProvider`
- `opentelemetry.sdk.trace.export.SimpleSpanProcessor`
- `opentelemetry.sdk.trace.export.in_memory_span_exporter.InMemorySpanExporter`
- `opentelemetry.trace`
- `pytest`

## Functions

### `setup_memory_tracing()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tracing.py` |
| **Line** | 12–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def setup_memory_tracing():
```

**Calls:** `InMemorySpanExporter()`, `TracerProvider()`, `fixture()`, `add_span_processor()`, `SimpleSpanProcessor()`, `create()`, `clear()`, `set_tracer_provider()`

**Imports:** `pytest`, `observability.tracing.extract_trace_context`, `observability.tracing.inject_trace_context`, `opentelemetry.trace`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.SimpleSpanProcessor`, `opentelemetry.sdk.trace.export.in_memory_span_exporter.InMemorySpanExporter`


### `test_span_hierarchy()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tracing.py` |
| **Line** | 29–48 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_span_hierarchy(setup_memory_tracing):
```

**Calls:** `start_as_current_span()`, `get_tracer()`, `set_attribute()`, `get_finished_spans()`, `len()`, `get_span_context()`

**Imports:** `pytest`, `observability.tracing.extract_trace_context`, `observability.tracing.inject_trace_context`, `opentelemetry.trace`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.SimpleSpanProcessor`, `opentelemetry.sdk.trace.export.in_memory_span_exporter.InMemorySpanExporter`


### `test_context_propagation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tracing.py` |
| **Line** | 50–75 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_context_propagation():
```

**Calls:** `start_as_current_span()`, `get_tracer()`, `extract_trace_context()`, `detach()`, `attach()`, `get_span_context()`, `inject_trace_context()`

**Imports:** `pytest`, `observability.tracing.extract_trace_context`, `observability.tracing.inject_trace_context`, `opentelemetry.trace`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.SimpleSpanProcessor`, `opentelemetry.sdk.trace.export.in_memory_span_exporter.InMemorySpanExporter`

