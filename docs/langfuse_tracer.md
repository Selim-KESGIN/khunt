# langfuse_tracer.py
**Path:** `/home/gm/_rag_system_pro/observability/langfuse_tracer.py`
**Functions:** 0 | **Classes:** 6
**Chunks:** 30

---

## Imports

- `langfuse.Langfuse`
- `logging`
- `os`
- `time`
- `typing.Any`

## Class: `LangfuseTracer`

Langfuse entegrasyon wrapper.

Graceful degrade: Eger API key veya Host yoksa veya baglanti 
hatasi varsa exception firlatmaz, sessizce disable olur.

**Methods:** 4

### `LangfuseTracer.__new__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 18–22 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__new__()`, `test_chunker_none_guard()`, `test_embedder_none_guard()`, `test_qm_none_guard()`, `__new__()`, `__deepcopy__()` |

**Signature:**
```python
def __new__(cls):
```

**Calls:** `super()`, `__new__()`, `_initialize()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `LangfuseTracer._initialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 24–51 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `__new__()`, `get_driver()`, `__new__()` |

**Signature:**
```python
def _initialize(self):
```

**Calls:** `Langfuse()`, `getenv()`, `info()`, `auth_check()`, `warning()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `LangfuseTracer.trace()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 53–77 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `run()`, `test_langfuse_tracer_graceful_degrade()`, `test_trace_score()`, `trace()`, `feedback_endpoint()` |

**Signature:**
```python
def trace(
```

Yeni bir trace baslatir.

**Calls:** `debug()`, `MockTrace()`, `trace()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `LangfuseTracer.flush()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 79–86 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `flush()` |

**Signature:**
```python
def flush(self):
```

Asenkron gonderimi bekler.

**Calls:** `flush()`, `warning()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


## Class: `MockEvent`

Mock event class representing custom trace events.

**Methods:** 2

### `MockEvent.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 152–155 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, name: str = "default_event", input: Any = None, output: Any = None):
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockEvent.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 157–160 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(self, *args, **kwargs):
```

**Calls:** `setattr()`, `items()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


## Class: `MockGeneration`

**Methods:** 3

### `MockGeneration.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 127–130 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, name: str = "mock-generation"):
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockGeneration.end()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 132–135 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_langfuse_tracer_graceful_degrade()`, `_mask_person()`, `detect_sections()` |

**Signature:**
```python
def end(self, *args, **kwargs):
```

**Calls:** `time()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockGeneration.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 136–136 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(self, *args, **kwargs): return self
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


## Class: `MockScore`

Mock score class for tracking Langfuse evaluations.

**Methods:** 2

### `MockScore.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 140–143 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, name: str = "relevance", value: float = 1.0, comment: str | None = None):
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockScore.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 145–148 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(self, *args, **kwargs):
```

**Calls:** `setattr()`, `items()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


## Class: `MockSpan`

**Methods:** 7

### `MockSpan.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 111–114 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, name: str = "mock-span"):
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockSpan.span()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 116–116 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def span(self, *args, **kwargs): return MockSpan(name=kwargs.get("name", "child-span"))
```

**Calls:** `get()`, `MockSpan()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockSpan.generation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 117–117 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_langfuse_tracer_graceful_degrade()` |

**Signature:**
```python
def generation(self, *args, **kwargs): return MockGeneration(name=kwargs.get("name", "child-generation"))
```

**Calls:** `MockGeneration()`, `get()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockSpan.event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 118–118 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def event(self, *args, **kwargs): return MockEvent(name=kwargs.get("name", "child-event"))
```

**Calls:** `get()`, `MockEvent()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockSpan.score()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 119–119 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `test_trace_score()`, `feedback_endpoint()` |

**Signature:**
```python
def score(self, *args, **kwargs): return MockScore(name=kwargs.get("name", "relevance"), value=kwargs.get("value", 1.0))
```

**Calls:** `MockScore()`, `get()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockSpan.end()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 120–123 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_langfuse_tracer_graceful_degrade()`, `_mask_person()`, `detect_sections()` |

**Signature:**
```python
def end(self, *args, **kwargs):
```

**Calls:** `time()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockSpan.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 124–124 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(self, *args, **kwargs): return self
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


## Class: `MockTrace`

Langfuse kapali oldugunda crash olmamasi icin mock object.

**Methods:** 6

### `MockTrace.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 91–92 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, id="mock-trace-id"):
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockTrace.span()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 94–95 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def span(self, *args, **kwargs):
```

**Calls:** `get()`, `MockSpan()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockTrace.generation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 97–98 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_langfuse_tracer_graceful_degrade()` |

**Signature:**
```python
def generation(self, *args, **kwargs):
```

**Calls:** `MockGeneration()`, `get()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockTrace.score()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 100–101 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `test_trace_score()`, `feedback_endpoint()` |

**Signature:**
```python
def score(self, *args, **kwargs):
```

**Calls:** `MockScore()`, `get()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockTrace.event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 103–104 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def event(self, *args, **kwargs):
```

**Calls:** `get()`, `MockEvent()`

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`


### `MockTrace.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/observability/langfuse_tracer.py` |
| **Line** | 106–107 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(self, *args, **kwargs):
```

**Imports:** `logging`, `os`, `typing.Any`, `langfuse.Langfuse`, `time`, `time`

