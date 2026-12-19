# test_dynamic_batch_size.py
**Path:** `/home/gm/_rag_system_pro/tests/test_dynamic_batch_size.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `ast`
- `unittest`

## Class: `TestDynamicBatchSize`

AST-level: dinamik batch size.

**Methods:** 5

### `TestDynamicBatchSize.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dynamic_batch_size.py` |
| **Line** | 17–24 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestDynamicBatchSize.test_get_dynamic_batch_size_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dynamic_batch_size.py` |
| **Line** | 26–33 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_get_dynamic_batch_size_method(self):
```

PipelineConfig.get_dynamic_batch_size() metodu var.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestDynamicBatchSize.test_dynamic_batch_uses_torch_cuda()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dynamic_batch_size.py` |
| **Line** | 35–41 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_dynamic_batch_uses_torch_cuda(self):
```

Dinamik batch size torch.cuda ile VRAM tespiti yapar.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestDynamicBatchSize.test_pipeline_computes_dynamic_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dynamic_batch_size.py` |
| **Line** | 43–52 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_pipeline_computes_dynamic_batch(self):
```

EmbeddingPipeline __init__'te _dynamic_batch_size hesaplanir.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestDynamicBatchSize.test_pipeline_uses_self_docs_per_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dynamic_batch_size.py` |
| **Line** | 54–67 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_pipeline_uses_self_docs_per_batch(self):
```

Pipeline self._docs_per_batch kullanir (dinamik).

**Calls:** `assertIn()`, `assertNotIn()`, `walk()`, `getattr()`, `isinstance()`

**Imports:** `ast`, `unittest`

