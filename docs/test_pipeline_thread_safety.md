# test_pipeline_thread_safety.py
**Path:** `/home/gm/_rag_system_pro/tests/test_pipeline_thread_safety.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `ast`
- `unittest`

## Class: `TestPipelineThreadSafety`

AST-level test: _process_batch_parallel thread-safety analizi.

**Methods:** 4

### `TestPipelineThreadSafety.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_pipeline_thread_safety.py` |
| **Line** | 18–21 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestPipelineThreadSafety.test_chunk_single_doc_no_embed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_pipeline_thread_safety.py` |
| **Line** | 23–36 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_chunk_single_doc_no_embed(self):
```

_chunk_single_doc embedding/upsert cagirmaz (sadece chunk).

**Calls:** `assertIn()`, `assertNotIn()`, `walk()`, `isinstance()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestPipelineThreadSafety.test_parallel_batch_embeds_after_chunking()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_pipeline_thread_safety.py` |
| **Line** | 38–56 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_parallel_batch_embeds_after_chunking(self):
```

_process_batch_parallel: GPU-CPU overlap mimarisi dogrulamasi.

ThreadPoolExecutor ile paralel chunking,
chunk'lar hazir oldukca GPU mikro-batch stream.
encode_documents executor.submit DISINDA (ana thread'de sirali).

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestPipelineThreadSafety.test_max_workers_default_is_safe()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_pipeline_thread_safety.py` |
| **Line** | 58–67 |
| **Type** | method |
| **Complexity** | 7  |

**Signature:**
```python
def test_max_workers_default_is_safe(self):
```

Varsayilan max_workers=1 seri calisir (guvenli).

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`

