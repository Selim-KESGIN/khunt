# file_connector.py
**Path:** `/home/gm/_rag_system_pro/connectors/file_connector.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `logging`
- `pathlib.Path`
- `typing.Any`

## Class: `FileSystemConnector`

Dosya sistemi tabanli arama connector'u.

Bir dizindeki metin dosyalarinda (txt, md) basit
string aramasi yapar. Buyuk dosyalar icin uygun degildir.

Properties:
    source_name: Kaynak adi.
    doc_type: Dokuman tipi.
    tenant_id: Qdrant tenant ID.

**Methods:** 8

### `FileSystemConnector.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 39–49 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `Path()`

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.from_db_record()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 52–59 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_load_connectors()`, `test_from_db_record()` |

**Signature:**
```python
def from_db_record(cls, record: dict[str, Any]) -> "FileSystemConnector":
```

search_sources tablosundan kayit olustur.

**Calls:** `cls()`

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.source_name()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 62–63 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def source_name(self) -> str:
```

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.doc_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 66–67 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def doc_type(self) -> str:
```

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.tenant_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 70–71 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def tenant_id(self) -> str:
```

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 77–131 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(self, query: str, top_k: int = 10) -> list[dict[str, Any]]:
```

Dosyalarda string aramasi yap.

Args:
    query: Arama sorgusu.
    top_k: Max sonuc sayisi.

Returns:
    SearchResult listesi.

**Calls:** `is_file()`, `str()`, `rglob()`, `read_text()`, `error()`, `exists()`, `len()`, `lower()`, `split()`, `debug()`

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.list_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 133–148 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_list_documents()` |

**Signature:**
```python
def list_documents(self, limit: int = 100) -> list[dict[str, Any]]:
```

Dizindeki dosyalari listele.

**Calls:** `str()`, `rglob()`, `exists()`, `len()`, `lower()`, `stat()`, `append()`

**Imports:** `logging`, `pathlib.Path`, `typing.Any`


### `FileSystemConnector.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/connectors/file_connector.py` |
| **Line** | 150–163 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, str]:
```

Connector saglik durumu.

**Calls:** `exists()`, `str()`

**Imports:** `logging`, `pathlib.Path`, `typing.Any`

