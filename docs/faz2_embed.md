# faz2_embed.py
**Path:** `/home/gm/_rag_system_pro/faz2_embed.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `FlagEmbedding.BGEM3FlagModel`
- `colbert_index.ColBERTCompressor`
- `concurrent.futures.ThreadPoolExecutor`
- `glob`
- `hashlib`
- `logging`
- `os`
- `pyarrow.parquet`
- `qdrant_client.QdrantClient`
- `qdrant_client.models.PointStruct`
- `qdrant_manager.QdrantManager`
- `ram_monitor.RAMMonitor`
- `sys`
- `time`
- `torch`

## Functions

### `point_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/faz2_embed.py` |
| **Line** | 37–39 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()` |

**Signature:**
```python
def point_id(doc_id, chunk_idx):
```

SHA-256 full hash → int64, collision ~imkansiz

**Calls:** `int()`, `sha256()`, `encode()`, `hexdigest()`

**Imports:** `glob`, `hashlib`, `logging`, `os`, `sys`, `time`, `concurrent.futures.ThreadPoolExecutor`, `pyarrow.parquet`


### `upsert_worker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/faz2_embed.py` |
| **Line** | 42–44 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def upsert_worker(qdrant, points):
```

Thread-safe async upsert

**Calls:** `upsert()`

**Imports:** `glob`, `hashlib`, `logging`, `os`, `sys`, `time`, `concurrent.futures.ThreadPoolExecutor`, `pyarrow.parquet`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/faz2_embed.py` |
| **Line** | 47–181 |
| **Type** | function |
| **Complexity** | 14 ⚠️ |

**Signature:**
```python
def main():
```

**Calls:** `is_high()`, `get()`, `ParquetFile()`, `is_available()`, `sorted()`, `to_pylist()`, `basename()`, `append()`, `result()`, `point_id()`

**Imports:** `glob`, `hashlib`, `logging`, `os`, `sys`, `time`, `concurrent.futures.ThreadPoolExecutor`, `pyarrow.parquet`

