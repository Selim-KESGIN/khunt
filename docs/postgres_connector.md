# postgres_connector.py
**Path:** `/home/gm/_rag_system_pro/connectors/postgres_connector.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `json`
- `logging`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `psycopg2.sql`
- `re`
- `typing.Any`

## Functions

### `list_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 225–264 |
| **Type** | function |
| **Complexity** | 5  |
| **Called by** | `test_list_documents()` |

**Signature:**
```python
def list_documents(self, limit: int = 100) -> list[dict[str, Any]]:
```

Tablodaki dokumanlari listele.

**Calls:** `execute()`, `str()`, `close()`, `join()`, `cursor()`, `locals()`, `error()`, `fetchall()`, `SQL()`, `Identifier()`

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`


## Class: `PostgresConnector`

PostgreSQL tabanli dinamik arama connector'u.

Herhangi bir PostgreSQL tablosunda full-text search yapar.
search_sources tablosundaki kayitlardan olusturulur.

Properties:
    source_name: Kaynak adi (gosterim icin).
    doc_type: Bu kaynaktaki dokuman tipi.
    tenant_id: Qdrant tenant ID.

**Methods:** 6

### `PostgresConnector.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 41–57 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`


### `PostgresConnector.from_db_record()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 60–77 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_load_connectors()`, `test_from_db_record()` |

**Signature:**
```python
def from_db_record(cls, record: dict[str, Any]) -> "PostgresConnector":
```

search_sources tablosundan kayit olustur.

Args:
    record: search_sources tablosundan bir satir.

Returns:
    PostgresConnector instance.

**Calls:** `loads()`, `cls()`, `get()`

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`


### `PostgresConnector.source_name()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 80–81 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def source_name(self) -> str:
```

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`


### `PostgresConnector.doc_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 84–85 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def doc_type(self) -> str:
```

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`


### `PostgresConnector.tenant_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 88–89 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def tenant_id(self) -> str:
```

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`


### `PostgresConnector.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/postgres_connector.py` |
| **Line** | 95–223 |
| **Type** | method |
| **Complexity** | 14 ⚠️ |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(self, query: str, top_k: int = 10) -> list[dict[str, Any]]:
```

PostgreSQL tablosunda FTS yap.

ILIKE + full-text search kombinasyonu.
Sayisal madde sorgulari (TCK 102, CMK 250) icin ILIKE fallback.

Args:
    query: Arama sorgusu.
    top_k: Max sonuc sayisi.

Returns:
    SearchResult listesi.

**Calls:** `group()`, `close()`, `join()`, `get()`, `float()`, `connect()`, `search()`, `append()`, `fetchone()`, `str()`

**Imports:** `json`, `logging`, `typing.Any`, `psycopg2`, `psycopg2.sql`, `psycopg2.extras.RealDictCursor`, `re`

