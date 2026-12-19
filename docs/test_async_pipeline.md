# test_async_pipeline.py
**Path:** `/home/gm/_rag_system_pro/tests/test_async_pipeline.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `ast`
- `unittest`

## Class: `TestAsyncPipeline`

AST-level: async pipeline entegrasyonu.

**Methods:** 6

### `TestAsyncPipeline.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline.py` |
| **Line** | 18–25 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestAsyncPipeline.test_async_pipeline_syntax()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline.py` |
| **Line** | 27–30 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_async_pipeline_syntax(self):
```

async_pipeline.py syntax hatasi yok.

**Calls:** `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestAsyncPipeline.test_process_stream_async()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline.py` |
| **Line** | 32–39 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_process_stream_async(self):
```

process_stream async metodu var.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestAsyncPipeline.test_run_has_async_mode_param()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline.py` |
| **Line** | 41–46 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_run_has_async_mode_param(self):
```

EmbeddingPipeline.run() async_mode parametresi alir.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestAsyncPipeline.test_run_delegates_to_async_pipeline()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline.py` |
| **Line** | 48–53 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_run_delegates_to_async_pipeline(self):
```

run() AsyncEmbeddingPipeline'a delegate eder.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestAsyncPipeline.test_pipeline_async_env_var()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline.py` |
| **Line** | 55–58 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_pipeline_async_env_var(self):
```

PIPELINE_ASYNC cevre degiskeni kontrol edilir.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`

