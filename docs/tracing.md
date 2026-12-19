# tracing.py
**Path:** `/home/gm/_rag_system_pro/observability/tracing.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `logging`
- `opentelemetry.exporter.otlp.proto.grpc.trace_exporter.OTLPSpanExporter`
- `opentelemetry.sdk.resources.Resource`
- `opentelemetry.sdk.trace.TracerProvider`
- `opentelemetry.sdk.trace.export.BatchSpanProcessor`
- `opentelemetry.sdk.trace.sampling.ParentBased`
- `opentelemetry.sdk.trace.sampling.TraceIdRatioBased`
- `opentelemetry.trace`
- `opentelemetry.trace.propagation.tracecontext.TraceContextTextMapPropagator`
- `os`

## Functions

### `setup_tracing()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/tracing.py` |
| **Line** | 16–64 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `setup_tracing_middleware()` |

**Signature:**
```python
def setup_tracing(service_name: str = "rag-pipeline") -> trace.Tracer:
```

OpenTelemetry tracing yapilandirmasi.

- Exporter: OTLP gRPC (Jaeger veya Tempo)
- Sampler: %10 ornekleme (TraceIdRatioBased(0.1)) parent varsa her zaman(AlwaysOn)
- Propagation: W3C Trace Context

Args:
    service_name: Izleme sistemindeki servis adi.
    
Returns:
    Kullanilabilir Tracer nesnesi.

**Calls:** `TracerProvider()`, `get_tracer()`, `add_span_processor()`, `OTLPSpanExporter()`, `create()`, `float()`, `set_tracer_provider()`, `getenv()`, `lower()`, `TraceIdRatioBased()`

**Imports:** `logging`, `os`, `opentelemetry.trace`, `opentelemetry.exporter.otlp.proto.grpc.trace_exporter.OTLPSpanExporter`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.BatchSpanProcessor`, `opentelemetry.sdk.trace.sampling.ParentBased`


### `get_tracer()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/tracing.py` |
| **Line** | 66–68 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `_get_tracer()`, `test_span_hierarchy()`, `test_context_propagation()`, `setup_tracing()`, `get_tracer()` |

**Signature:**
```python
def get_tracer(module_name: str) -> trace.Tracer:
```

Moduller icin tracer alir.

**Calls:** `get_tracer()`

**Imports:** `logging`, `os`, `opentelemetry.trace`, `opentelemetry.exporter.otlp.proto.grpc.trace_exporter.OTLPSpanExporter`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.BatchSpanProcessor`, `opentelemetry.sdk.trace.sampling.ParentBased`


### `inject_trace_context()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/tracing.py` |
| **Line** | 70–73 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_context_propagation()` |

**Signature:**
```python
def inject_trace_context(headers: dict) -> dict:
```

Mevcut trace context'ini header'lara enjekte eder. (Orn: Celery task'ina gecerken)

**Calls:** `inject()`, `TraceContextTextMapPropagator()`

**Imports:** `logging`, `os`, `opentelemetry.trace`, `opentelemetry.exporter.otlp.proto.grpc.trace_exporter.OTLPSpanExporter`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.BatchSpanProcessor`, `opentelemetry.sdk.trace.sampling.ParentBased`


### `extract_trace_context()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/tracing.py` |
| **Line** | 75–77 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_context_propagation()`, `ingest_document_task()` |

**Signature:**
```python
def extract_trace_context(headers: dict) -> object | None:
```

Header'lardan trace context'i cikartir.

**Calls:** `TraceContextTextMapPropagator()`, `extract()`

**Imports:** `logging`, `os`, `opentelemetry.trace`, `opentelemetry.exporter.otlp.proto.grpc.trace_exporter.OTLPSpanExporter`, `opentelemetry.sdk.resources.Resource`, `opentelemetry.sdk.trace.TracerProvider`, `opentelemetry.sdk.trace.export.BatchSpanProcessor`, `opentelemetry.sdk.trace.sampling.ParentBased`

