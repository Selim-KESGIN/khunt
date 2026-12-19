# ingestion_stream_v2.py
**Path:** `/home/gm/_rag_system_pro/ingestion_stream_v2.py`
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
- `semantic_chunker.SemanticChunker`
- `sys`
- `time`

## Functions

### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_stream_v2.py` |
| **Line** | 40–145 |
| **Type** | function |
| **Complexity** | 13 ⚠️ |

**Signature:**
```python
def main():
```

**Calls:** `close()`, `int()`, `hexdigest()`, `connect()`, `split()`, `encode_all()`, `append()`, `fetchone()`, `ColBERTCompressor()`, `encode()`

**Imports:** `os`, `sys`, `hashlib`, `logging`, `time`, `psycopg2`, `colbert_index.ColBERTCompressor`, `config.get_config`

