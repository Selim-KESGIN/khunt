# test_async_pipeline_unit.py
**Path:** `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py`
**Functions:** 0 | **Classes:** 5
**Chunks:** 18

---

## Imports

- `async_pipeline.AsyncEmbeddingPipeline`
- `asyncio`
- `numpy`
- `typing.Any`
- `unittest`
- `unittest.mock.patch`

## Class: `MockChunk`

Chunk mock'u.

**Methods:** 1

### `MockChunk.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 21–23 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, text: str, chunk_id: str = "c1"):
```

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


## Class: `MockChunker`

Chunker mock'u.

**Methods:** 1

### `MockChunker.chunk_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 37–40 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `main()`, `chunk_batch()`, `chunk_document()`, `test_chunker()`, `_process_document()`, `_chunk_single_doc()`, `test_step1_chunking()`, `main()` |

**Signature:**
```python
def chunk_document(
```

**Calls:** `MockChunk()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


## Class: `MockEmbedder`

Embedder mock'u — encoding yerine sabit vektor dondurur.

**Methods:** 2

### `MockEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 28–29 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(self, texts: list[str]) -> list[list[float]]:
```

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `MockEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 31–32 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False):
```

**Calls:** `array()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


## Class: `MockQdrantManager`

QdrantManager mock'u.

**Methods:** 2

### `MockQdrantManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 45–46 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `MockQdrantManager.upsert_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 48–50 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_qdrant_manager()`, `_process_document()`, `_flush_gpu_batch()`, `test_step3_qdrant_upsert()`, `main()` |

**Signature:**
```python
def upsert_chunks(self, chunks, vectors):
```

**Calls:** `append()`, `len()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


## Class: `TestAsyncPipelineUnit`

AsyncEmbeddingPipeline izole unit testleri.

**Methods:** 7

### `TestAsyncPipelineUnit.setUp()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 56–65 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUp(self):
```

Her test oncesi mock'lari olustur.

**Calls:** `MockEmbedder()`, `MockQdrantManager()`, `MockChunker()`, `AsyncEmbeddingPipeline()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `TestAsyncPipelineUnit.test_chunker_none_guard()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 71–82 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_chunker_none_guard(self):
```

_async_chunk: chunker None ise RuntimeError firlatir.

**Calls:** `assertIn()`, `str()`, `run()`, `__new__()`, `_async_chunk()`, `assertRaises()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `TestAsyncPipelineUnit.test_embedder_none_guard()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 84–94 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedder_none_guard(self):
```

_async_embed: embedder None ise RuntimeError firlatir.

**Calls:** `assertIn()`, `str()`, `run()`, `__new__()`, `_async_embed()`, `MockChunk()`, `assertRaises()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `TestAsyncPipelineUnit.test_qm_none_guard()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 96–107 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_qm_none_guard(self):
```

_async_upsert: qm None ise RuntimeError firlatir.

**Calls:** `assertIn()`, `str()`, `run()`, `__new__()`, `_async_upsert()`, `MockChunk()`, `assertRaises()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `TestAsyncPipelineUnit.test_async_embed_calls_encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 113–123 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_async_embed_calls_encode_documents(self):
```

_async_embed embedder.encode_documents cagirir.

**Calls:** `run()`, `_async_embed()`, `len()`, `assertEqual()`, `MockChunk()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `TestAsyncPipelineUnit.test_count_docs_max_docs_param()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 129–138 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_count_docs_max_docs_param(self):
```

_count_docs max_docs parametresi alir.

**Calls:** `run()`, `Exception()`, `assertEqual()`, `_count_docs()`, `patch()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`


### `TestAsyncPipelineUnit.test_upsert_records_to_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_async_pipeline_unit.py` |
| **Line** | 144–157 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_upsert_records_to_qdrant(self):
```

_async_upsert QdrantManager'a yazar.

**Calls:** `run()`, `_async_upsert()`, `len()`, `assertEqual()`, `MockChunk()`

**Imports:** `unittest`, `typing.Any`, `unittest.mock.patch`, `numpy`, `async_pipeline.AsyncEmbeddingPipeline`, `asyncio`, `asyncio`, `asyncio`

