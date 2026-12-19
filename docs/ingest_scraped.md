# ingest_scraped.py
**Path:** `/home/gm/_rag_system_pro/scrapers/ingest_scraped.py`
**Functions:** 1 | **Classes:** 0
**Chunks:** 1

---

## Imports

- `config.get_config`
- `logging`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`

## Functions

### `ingest_scraped_kanunlar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/ingest_scraped.py` |
| **Line** | 25–70 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
def ingest_scraped_kanunlar(
```

Scraped kanunlari PostgreSQL'e kaydet.

Args:
    kanunlar: [{"doc_id", "title", "text", "date"}].

Returns:
    Kaydedilen kanun sayisi.

Raises:
    RuntimeError: PostgreSQL'e baglanilamazsa.

**Calls:** `execute()`, `close()`, `get()`, `cursor()`, `error()`, `get_config()`, `connect()`, `len()`, `info()`, `commit()`

**Imports:** `logging`, `config.get_config`, `psycopg2`, `psycopg2.extras.RealDictCursor`

