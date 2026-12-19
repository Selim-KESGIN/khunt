# test_langfuse.py
**Path:** `/home/gm/_rag_system_pro/tests/test_langfuse.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `observability.langfuse_tracer.LangfuseTracer`
- `os`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_env_vars()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_langfuse.py` |
| **Line** | 9–15 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_env_vars():
```

**Calls:** `dict()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `observability.langfuse_tracer.LangfuseTracer`


### `test_langfuse_tracer_initialization()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_langfuse.py` |
| **Line** | 17–33 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_langfuse_tracer_initialization(mock_env_vars):
```

**Calls:** `LangfuseTracer()`, `assert_called_once_with()`, `MagicMock()`, `patch()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `observability.langfuse_tracer.LangfuseTracer`


### `test_langfuse_tracer_graceful_degrade()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_langfuse.py` |
| **Line** | 35–47 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_langfuse_tracer_graceful_degrade():
```

**Calls:** `hasattr()`, `generation()`, `end()`, `LangfuseTracer()`, `trace()`, `dict()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `observability.langfuse_tracer.LangfuseTracer`


### `test_trace_score()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_langfuse.py` |
| **Line** | 49–73 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_trace_score(mock_env_vars):
```

**Calls:** `assert_called_with()`, `MagicMock()`, `LangfuseTracer()`, `trace()`, `patch()`, `score()`

**Imports:** `os`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `observability.langfuse_tracer.LangfuseTracer`

