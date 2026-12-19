# test_connectors.py
**Path:** `/home/gm/_rag_system_pro/tests/test_connectors.py`
**Functions:** 1 | **Classes:** 8
**Chunks:** 50

---

## Imports

- `ast`
- `connectors.file_connector.FileSystemConnector`
- `connectors.postgres_connector.PostgresConnector`
- `hybrid_search.PostgreSearch`
- `interfaces.SearchConnector`
- `interfaces.SearchSourceRegistry`
- `os`
- `shutil`
- `sys`
- `tempfile`
- `typing.Any`
- `unittest`
- `unittest.mock.patch`

## Functions

### `make_mock_connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 92–103 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_search_basic()`, `test_health_ok()` |

**Signature:**
```python
def make_mock_connect(rows: list[dict[str, Any]]):
```

Mock psycopg2.connect fabrikasi.

Args:
    rows: Sorgu sonucu olarak dondurulecek satirlar.

Returns:
    Mock fonksiyon; psycopg2.connect yerine kullanilir.

**Calls:** `MockConnection()`, `MockCursor()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `MockConnection`

Mock psycopg2 connection.

**Methods:** 5

### `MockConnection.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 75–77 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, cursor_instance: MockCursor):
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockConnection.cursor()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 79–80 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `_count_docs()`, `record_search()`, `_get_popular_suggestions()` |

**Signature:**
```python
def cursor(self, cursor_factory=None):
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockConnection.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 82–83 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockConnection.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 85–86 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self):
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockConnection.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 88–89 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __exit__(self, *args):
```

**Calls:** `close()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `MockCursor`

Mock psycopg2 cursor (RealDictCursor benzeri).

execute() cagrildiginda onceden tanimli sonuclari dondurur.

**Methods:** 6

### `MockCursor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 46–48 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, predefined_results: list[dict[str, Any]] = None):
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockCursor.execute()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 50–53 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `_count_docs()`, `record_search()`, `_get_popular_suggestions()` |

**Signature:**
```python
def execute(self, sql: str, params=None) -> None:
```

Sorgu calistir; parametreleri kaydet.

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockCursor.fetchall()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 55–57 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_get_popular_suggestions()`, `_get_document_suggestions()`, `poll_pending_events()`, `get_versions()`, `get_suggestions()`, `search_advanced()`, `main()`, `_fetch_pg_docs()` |

**Signature:**
```python
def fetchall(self) -> list[dict[str, Any]]:
```

Tum sonuclari dondur.

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockCursor.fetchone()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 59–63 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_count_docs()`, `record_search()`, `get_stats()`, `publish_event()` |

**Signature:**
```python
def fetchone(self) -> dict[str, Any]:
```

Tek sonuc dondur.

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockCursor.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 65–66 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self):
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `MockCursor.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 68–69 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __exit__(self, *args):
```

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `TestASTStructure`

AST seviyesinde yapisal dogrulama.

**Methods:** 5

### `TestASTStructure.test_postgres_connector_has_required_methods()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 561–579 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_postgres_connector_has_required_methods(self) -> None:
```

PostgresConnector'da zorunlu metodlar var.

**Calls:** `assertIn()`, `read()`, `join()`, `next()`, `open()`, `walk()`, `assertIsNotNone()`, `isinstance()`, `parse()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestASTStructure.test_file_connector_has_required_methods()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 581–599 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_file_connector_has_required_methods(self) -> None:
```

FileSystemConnector'da zorunlu metodlar var.

**Calls:** `assertIn()`, `read()`, `join()`, `next()`, `open()`, `walk()`, `assertIsNotNone()`, `isinstance()`, `parse()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestASTStructure.test_search_source_registry_has_required_methods()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 601–620 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_source_registry_has_required_methods(self) -> None:
```

SearchSourceRegistry'de zorunlu metodlar var.

**Calls:** `assertIn()`, `read()`, `join()`, `next()`, `open()`, `walk()`, `assertIsNotNone()`, `isinstance()`, `parse()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestASTStructure.test_postgresearch_has_search_all_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 622–640 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_postgresearch_has_search_all_sources(self) -> None:
```

PostgreSearch'de search_all_sources metodu var.

**Calls:** `assertIn()`, `read()`, `join()`, `next()`, `open()`, `walk()`, `assertIsNotNone()`, `isinstance()`, `parse()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestASTStructure.test_ragbackend_has_source_methods()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 642–660 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_ragbackend_has_source_methods(self) -> None:
```

RAGBackend'de kaynak yonetimi metodlari var.

**Calls:** `assertIn()`, `read()`, `join()`, `next()`, `open()`, `walk()`, `assertIsNotNone()`, `isinstance()`, `parse()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `TestFileSystemConnector`

FileSystemConnector birim testleri.

**Methods:** 9

### `TestFileSystemConnector.setUp()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 253–262 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUp(self) -> None:
```

Gecici dosya sistemi olustur.

**Calls:** `open()`, `join()`, `mkdtemp()`, `write()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.tearDown()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 264–267 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def tearDown(self) -> None:
```

Gecici dosyalari temizle.

**Calls:** `rmtree()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_search_txt_files()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 269–285 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_txt_files(self) -> None:
```

TXT dosyalarinda arama yapar.

**Calls:** `assertIn()`, `FileSystemConnector()`, `len()`, `assertEqual()`, `lower()`, `search()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_search_md_files()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 287–302 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_md_files(self) -> None:
```

MD dosyalarinda arama yapar.

**Calls:** `FileSystemConnector()`, `search()`, `len()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_search_multiple_extensions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 304–318 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_multiple_extensions(self) -> None:
```

Birden fazla uzanti ile arama yapar.

**Calls:** `FileSystemConnector()`, `search()`, `len()`, `assertGreaterEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_search_no_match()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 320–333 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_no_match(self) -> None:
```

Eslesme yoksa bos liste doner.

**Calls:** `FileSystemConnector()`, `search()`, `len()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_search_empty_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 335–348 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_empty_query(self) -> None:
```

Bos sorgu bos sonuc doner.

**Calls:** `FileSystemConnector()`, `search()`, `len()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_list_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 350–363 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_list_documents(self) -> None:
```

Dosyalari listeler.

**Calls:** `FileSystemConnector()`, `list_documents()`, `len()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestFileSystemConnector.test_health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 365–379 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_health(self) -> None:
```

Saglik kontrolu.

**Calls:** `FileSystemConnector()`, `assertEqual()`, `health()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `TestPostgreSearchDynamic`

PostgreSearch dinamik kaynak testleri.

**Methods:** 3

### `TestPostgreSearchDynamic.test_search_all_sources_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 522–529 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_all_sources_empty(self) -> None:
```

Bos connector listesi ile bos sonuc doner.

**Calls:** `PostgreSearch()`, `search_all_sources()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgreSearchDynamic.test_reload_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 531–542 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_reload_sources(self) -> None:
```

reload_sources cache'i temizler.

**Calls:** `PostgreSearch()`, `assertFalse()`, `assertEqual()`, `reload_sources()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgreSearchDynamic.test_close_idempotent()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 544–551 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_close_idempotent(self) -> None:
```

close() coklu cagrida hata vermez.

**Calls:** `PostgreSearch()`, `close()`, `assertIsNone()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `TestPostgresConnector`

PostgresConnector birim testleri.

**Methods:** 7

### `TestPostgresConnector.test_source_name_property()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 113–127 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_source_name_property(self) -> None:
```

source_name property dogru doner.

**Calls:** `PostgresConnector()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgresConnector.test_search_basic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 129–154 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_basic(self) -> None:
```

search() temel arama yapar.

**Calls:** `assertIn()`, `make_mock_connect()`, `PostgresConnector()`, `len()`, `assertEqual()`, `search()`, `patch()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgresConnector.test_search_empty_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 156–169 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_empty_query(self) -> None:
```

Bos sorgu bos sonuc doner.

**Calls:** `PostgresConnector()`, `search()`, `len()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgresConnector.test_search_exception_handling()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 171–187 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_exception_handling(self) -> None:
```

Veritabani hatasinda bos sonuc doner (crash olmaz).

**Calls:** `PostgresConnector()`, `Exception()`, `len()`, `assertEqual()`, `search()`, `patch()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgresConnector.test_from_db_record()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 189–206 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_from_db_record(self) -> None:
```

search_sources tablosundan kayit olusturur.

**Calls:** `from_db_record()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgresConnector.test_health_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 208–225 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_ok(self) -> None:
```

health() basarili durum doner.

**Calls:** `health()`, `PostgresConnector()`, `assertEqual()`, `patch()`, `make_mock_connect()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestPostgresConnector.test_health_failure()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 227–243 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_failure(self) -> None:
```

health() basarisiz durum doner.

**Calls:** `health()`, `PostgresConnector()`, `Exception()`, `assertEqual()`, `patch()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `TestProtocolCompliance`

SearchConnector protokol uyumluluk testleri.

**Methods:** 2

### `TestProtocolCompliance.test_postgres_implements_protocol()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 484–498 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_postgres_implements_protocol(self) -> None:
```

PostgresConnector SearchConnector protokolunu implemente eder.

**Calls:** `PostgresConnector()`, `assertIsInstance()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestProtocolCompliance.test_file_connector_implements_protocol()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 500–512 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_file_connector_implements_protocol(self) -> None:
```

FileSystemConnector SearchConnector protokolunu implemente eder.

**Calls:** `FileSystemConnector()`, `assertIsInstance()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


## Class: `TestSearchSourceRegistry`

SearchSourceRegistry birim testleri.

**Methods:** 4

### `TestSearchSourceRegistry.test_register_and_get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 389–408 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_register_and_get(self) -> None:
```

Connector kaydet ve geri al.

**Calls:** `get()`, `SearchSourceRegistry()`, `PostgresConnector()`, `register()`, `assertIsNotNone()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestSearchSourceRegistry.test_unregister()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 410–429 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_unregister(self) -> None:
```

Connector kaydini sil.

**Calls:** `assertFalse()`, `SearchSourceRegistry()`, `assertTrue()`, `PostgresConnector()`, `has_source()`, `register()`, `unregister()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestSearchSourceRegistry.test_get_active_connectors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 431–452 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_active_connectors(self) -> None:
```

Aktif connector'lari listele.

**Calls:** `SearchSourceRegistry()`, `PostgresConnector()`, `register()`, `get_active_connectors()`, `len()`, `assertEqual()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`


### `TestSearchSourceRegistry.test_list_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connectors.py` |
| **Line** | 454–474 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_list_sources(self) -> None:
```

Kaynaklari listele.

**Calls:** `SearchSourceRegistry()`, `PostgresConnector()`, `register()`, `len()`, `assertEqual()`, `list_sources()`

**Imports:** `os`, `sys`, `tempfile`, `unittest`, `typing.Any`, `unittest.mock.patch`, `connectors.postgres_connector.PostgresConnector`, `connectors.postgres_connector.PostgresConnector`

