# faz1_worker.py
**Path:** `/home/gm/_rag_system_pro/faz1_worker.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `argparse`
- `logging`
- `os`
- `psycopg2`
- `psycopg2.sql`
- `pyarrow`
- `pyarrow.parquet`
- `semantic_chunker.SemanticChunker`
- `sys`

## Functions

### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/faz1_worker.py` |
| **Line** | 22–97 |
| **Type** | function |
| **Complexity** | 26 ⚠️ |

**Signature:**
```python
def main():
```

**Calls:** `add_argument()`, `Identifier()`, `connect()`, `list()`, `append()`, `exists()`, `parse_args()`, `chunk_document()`, `cursor()`, `fetchall()`

**Imports:** `argparse`, `logging`, `os`, `sys`, `psycopg2`, `psycopg2.sql`, `semantic_chunker.SemanticChunker`, `pyarrow`

