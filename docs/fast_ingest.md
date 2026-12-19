# fast_ingest.py
**Path:** `/home/gm/_rag_system_pro/fast_ingest.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `logging`
- `psycopg2`
- `psycopg2.sql`
- `qdrant_client.QdrantClient`
- `qdrant_client.models.PointStruct`
- `semantic_chunker.SemanticChunker`
- `sentence_transformers.SentenceTransformer`
- `time`
- `torch`

## Functions

### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/fast_ingest.py` |
| **Line** | 32–179 |
| **Type** | function |
| **Complexity** | 23 ⚠️ |

**Signature:**
```python
def main():
```

**Calls:** `write()`, `close()`, `is_available()`, `open()`, `Identifier()`, `connect()`, `append()`, `hash()`, `fetchone()`, `encode()`

**Imports:** `logging`, `time`, `psycopg2`, `psycopg2.sql`, `torch`, `qdrant_client.QdrantClient`, `qdrant_client.models.PointStruct`, `semantic_chunker.SemanticChunker`

