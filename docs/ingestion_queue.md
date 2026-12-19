# ingestion_queue.py
**Path:** `/home/gm/_rag_system_pro/ingestion_queue.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `concurrent.futures.ThreadPoolExecutor`
- `concurrent.futures.as_completed`
- `config.get_config`
- `embedder_factory.EmbedderFactory`
- `hashlib`
- `logging`
- `os`
- `psycopg2`
- `qdrant_client.QdrantClient`
- `qdrant_client.models`
- `queue`
- `semantic_chunker.SemanticChunker`
- `sys`
- `threading`
- `time`

## Functions

### `cpu_producer()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_queue.py` |
| **Line** | 34–62 |
| **Type** | function |
| **Complexity** | 11 ⚠️ |

**Signature:**
```python
def cpu_producer():
```

**Calls:** `close()`, `as_completed()`, `connect()`, `split()`, `append()`, `result()`, `error()`, `isinstance()`, `len()`, `range()`

**Imports:** `hashlib`, `logging`, `os`, `queue`, `sys`, `threading`, `time`, `concurrent.futures.ThreadPoolExecutor`


### `gpu_worker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_queue.py` |
| **Line** | 64–88 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
def gpu_worker():
```

GPU: embed → upsert_queue. I/O beklemez.

**Calls:** `PointStruct()`, `sha256()`, `get()`, `info()`, `is_set()`, `int()`, `encode()`, `encode_documents()`, `create()`, `hexdigest()`

**Imports:** `hashlib`, `logging`, `os`, `queue`, `sys`, `threading`, `time`, `concurrent.futures.ThreadPoolExecutor`


### `io_worker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_queue.py` |
| **Line** | 90–105 |
| **Type** | function |
| **Complexity** | 5  |

**Signature:**
```python
def io_worker():
```

I/O: upsert_queue → Qdrant. Sıralı, tek thread.

**Calls:** `close()`, `get()`, `is_set()`, `upsert()`, `time()`, `connect()`, `len()`, `QdrantClient()`, `range()`, `info()`

**Imports:** `hashlib`, `logging`, `os`, `queue`, `sys`, `threading`, `time`, `concurrent.futures.ThreadPoolExecutor`

