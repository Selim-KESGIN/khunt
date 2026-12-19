# ingest_yargitay.py
**Path:** `/home/gm/_rag_system_pro/ingest_yargitay.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `colbert_index.ColBERTCompressor`
- `config.get_config`
- `embedder_factory.EmbedderFactory`
- `hashlib`
- `logging`
- `os`
- `psycopg2`
- `qdrant_client.QdrantClient`
- `qdrant_client.models`
- `qdrant_manager.QdrantManager`
- `semantic_chunker.SemanticChunker`
- `sys`
- `time`

## Functions

### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingest_yargitay.py` |
| **Line** | 23–110 |
| **Type** | function |
| **Complexity** | 17 ⚠️ |

**Signature:**
```python
def main():
```

**Calls:** `close()`, `int()`, `hexdigest()`, `connect()`, `split()`, `encode_all()`, `append()`, `compress()`, `fetchone()`, `ColBERTCompressor()`

**Imports:** `hashlib`, `logging`, `os`, `sys`, `time`, `psycopg2`, `colbert_index.ColBERTCompressor`, `config.get_config`

