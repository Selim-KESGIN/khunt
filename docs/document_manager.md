# document_manager.py
**Path:** `/home/gm/_rag_system_pro/document_manager.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 20

---

## Imports

- `api.api_exceptions.DatabaseError`
- `api.api_exceptions.NotFoundError`
- `api.api_exceptions.ValidationError`
- `config.get_config`
- `dataclasses.dataclass`
- `logging`
- `os`
- `pipeline_orchestrator.OutboxManager`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `psycopg2.sql`
- `qdrant_manager.QdrantManager`
- `sys`
- `typing.Any`

## Class: `Document`

Tam dokuman veri yapisi.

Attributes:
    id: Dokuman ID (None = yeni).
    mevzuat_adi: Mevzuat adi.
    metin: Dokuman metni.
    kategori: Kategori.
    ad: Kisa ad.
    doc_type: kanun veya yonetmelik.
    created_at: Olusturulma zamani.
    updated_at: Son guncelleme zamani.

**Methods:** 1

### `Document.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 133–151 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self, include_text: bool = False) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

Args:
    include_text: True ise metin alanini da dahil et.
        Varsayilan False (metin cok buyuk olabilir).

**Calls:** `len()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


## Class: `DocumentManager`

Gelistirilmis dokuman CRUD yoneticisi.

Kanun ve yonetmelikler icin tam kapsamli CRUD islemleri,
versiyonlama, batch islemler ve arama onerileri saglar.

Kullanim:
    dm = DocumentManager()

    # CRUD
    doc_id = dm.create("Egitim Kanunu", "Metin...", "Egitim", "egitim_kanunu", "kanun")
    doc = dm.get(doc_id, "kanun")
    dm.update(doc_id, "kanun", mevzuat_adi="Egitim Kanunu (Guncel)")
    dm.delete(doc_id, "kanun")

    # Versiyonlama
    versions = dm.get_versions(doc_id, "kanun")

    #

**Methods:** 15

### `DocumentManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 195–196 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, dsn: str | None = None) -> None:
```

**Calls:** `get_config()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager._get_table()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 202–220 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `create()`, `get()`, `update()`, `delete()`, `search_advanced()` |

**Signature:**
```python
def _get_table(self, doc_type: str) -> str:
```

Dokuman tipine gore tablo adini dondur.

Args:
    doc_type: kanun veya yonetmelik.

Returns:
    str: Tablo adi.

Raises:
    ValidationError: Gecersiz doc_type.

**Calls:** `ValidationError()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager._get_connection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 222–238 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_record_version()`, `create()`, `get()`, `update()`, `delete()`, `get_versions()`, `get_suggestions()`, `search_advanced()` |

**Signature:**
```python
def _get_connection(self):
```

PostgreSQL baglantisi olustur.

Returns:
    psycopg2 connection objesi.

Raises:
    DatabaseError: Baglanti hatasi.
    
Caller's responsibility: Baglantiyi kapatmak (conn.close() veya context manager).

**Calls:** `str()`, `error()`, `connect()`, `DatabaseError()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager._register_outbox()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 240–259 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `create()`, `update()` |

**Signature:**
```python
def _register_outbox(self, doc_id: int, doc_type: str) -> None:
```

Dokumani outbox'a kaydet (embedding tetiklemek icin).

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.

Side Effects:
    - embedding_outbox tablosuna INSERT yapar.

**Calls:** `close()`, `OutboxManager()`, `enqueue()`, `debug()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager._remove_from_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 261–280 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `update()`, `delete()` |

**Signature:**
```python
def _remove_from_qdrant(self, doc_id: int, doc_type: str) -> None:
```

Dokumani Qdrant'tan sil.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.

Side Effects:
    - Qdrant'tan ilgili chunk'lari siler.

**Calls:** `str()`, `QdrantManager()`, `delete_by_doc_id()`, `connect()`, `debug()`, `disconnect()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager._record_version()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 282–321 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `update()` |

**Signature:**
```python
def _record_version(
```

Versiyon kaydi olustur.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    changed_fields: Degisen alanlar listesi.

Side Effects:
    - document_versions tablosuna INSERT yapar.

**Calls:** `execute()`, `close()`, `cursor()`, `_get_connection()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.create()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 327–392 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `batch_create()`, `_init()`, `_init()`, `handle_ingest()`, `handle_search()`, `encode_documents()`, `__init__()`, `_get_embedder()` |

**Signature:**
```python
def create(
```

Yeni dokuman olustur.

PostgreSQL'e ekler ve outbox'a kaydederek otomatik
embedding tetikler.

Args:
    mevzuat_adi: Mevzuat adi.
    metin: Dokuman metni.
    kategori: Kategori.
    ad: Kisa ad.
    doc_type: kanun veya yonetmelik.

Returns:
    int: Olusturulan dokuman ID.

Raises:
    ValidationError: Gecersiz doc_type veya bos alan.
    DatabaseError: Veritabani hatasi.

Side Effects:
    - PostgreSQL'e INSERT.
    - Outbox'a kayit (async embedding).

**Calls:** `_register_outbox()`, `execute()`, `fetchone()`, `close()`, `_get_table()`, `str()`, `cursor()`, `Identifier()`, `_get_connection()`, `error()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 394–458 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(
```

Dokuman detayini getir.

Args:
    doc_id: Dokuman ID.
    doc_type: kanun veya yonetmelik.
    include_text: True ise metni de dahil et.

Returns:
    Document: Dokuman verisi.

Raises:
    NotFoundError: Dokuman bulunamazsa.
    DatabaseError: Veritabani hatasi.

**Calls:** `execute()`, `fetchone()`, `close()`, `_get_table()`, `NotFoundError()`, `str()`, `cursor()`, `Identifier()`, `_get_connection()`, `error()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 460–567 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(
```

Dokuman guncelle.

Saglanan alanlari gunceller; saglanmayanlar dokunulmaz.
Versiyon kaydi otomatik olarak olusturulur.
Metin degistiyse embedding yenilenir.

Args:
    doc_id: Dokuman ID.
    doc_type: kanun veya yonetmelik.
    mevzuat_adi: Yeni mevzuat adi (opsiyonel).
    metin: Yeni metin (opsiyonel).
    kategori: Yeni kategori (opsiyonel).
    ad: Yeni ad (opsiyonel).

Returns:
    bool: True ise guncelleme basarili.

Raises:
    NotFoundError: Dokuman bulunamazsa.
    DatabaseError: Verit

**Calls:** `_register_outbox()`, `close()`, `join()`, `Identifier()`, `_get_connection()`, `DatabaseError()`, `append()`, `fetchone()`, `str()`, `error()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.delete()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 569–621 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `batch_delete()`, `clear()`, `delete_by_doc_id()`, `test_delete_not_found()`, `delete_doc()`, `delete_document()`, `batch_delete_documents()` |

**Signature:**
```python
def delete(self, doc_id: int, doc_type: str) -> bool:
```

Dokuman sil.

PostgreSQL'den ve Qdrant'tan siler.

Args:
    doc_id: Dokuman ID.
    doc_type: kanun veya yonetmelik.

Returns:
    bool: True ise silme basarili.

Raises:
    NotFoundError: Dokuman bulunamazsa.

Side Effects:
    - PostgreSQL'den DELETE.
    - Qdrant'tan ilgili chunk'lari siler.
    - Versiyon gecmisi silinmez (audit trail korunur).

**Calls:** `execute()`, `fetchone()`, `close()`, `_get_table()`, `NotFoundError()`, `info()`, `cursor()`, `Identifier()`, `_get_connection()`, `error()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.get_versions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 627–687 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `document_versions()` |

**Signature:**
```python
def get_versions(
```

Dokuman versiyon gecmisini getir.

Args:
    doc_id: Dokuman ID.
    doc_type: kanun veya yonetmelik.
    limit: Maksimum kayit sayisi.

Returns:
    List[DocumentVersion]: Versiyon kayitlari (en yeni en basta).

Note:
    Versiyon tablosu ilk cagrida otomatik olusturulur.

**Calls:** `execute()`, `DocumentVersion()`, `close()`, `fetchone()`, `fetchall()`, `cursor()`, `_get_connection()`, `error()`, `isoformat()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.batch_create()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 693–727 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_batch_create_empty()`, `batch_create_documents()` |

**Signature:**
```python
def batch_create(
```

Toplu dokuman ekle.

Args:
    docs: Dokuman dict listesi. Her dict:
        {mevzuat_adi, metin, kategori, ad, doc_type}

Returns:
    Dict: {"created": [id listesi], "failed": [hata listesi]}.

Performance:
    ~300-500 ms (100 dokuman).

**Calls:** `str()`, `get()`, `create()`, `append()`, `len()`, `enumerate()`, `info()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.batch_delete()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 729–753 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_batch_delete_empty()`, `batch_delete_documents()` |

**Signature:**
```python
def batch_delete(
```

Toplu dokuman sil.

Args:
    ids: (doc_id, doc_type) tuple listesi.
        Ornek: [(1, "kanun"), (2, "yonetmelik")]

Returns:
    Dict: {"deleted": sayi, "failed": [hata listesi]}.

**Calls:** `str()`, `delete()`, `append()`, `len()`, `info()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.get_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 759–820 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `get_suggestions_with_meta()`, `_search_internal()`, `test_get_suggestions_short_query()`, `test_get_suggestions_empty()`, `document_suggestions()`, `search_suggestions_endpoint()`, `search_suggestions()` |

**Signature:**
```python
def get_suggestions(
```

Arama onerileri uret (autocomplete).

Mevzuat adlarinda ILIKE arama yapar.

Args:
    partial: Kullanicinin girdigi kismi metin.
    max_suggestions: Maksimum oneri sayisi.

Returns:
    List[str]: Oneri metinleri listesi.

Performance:
    ~50-100 ms; PostgreSQL ILIKE sorgusu.

Security:
    partial parametresi parameterized query ile islenir.

**Calls:** `execute()`, `cursor()`, `fetchall()`, `_get_connection()`, `error()`, `len()`, `strip()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


### `DocumentManager.search_advanced()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 826–944 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `test_search_advanced_params()`, `advanced_document_search()` |

**Signature:**
```python
def search_advanced(
```

Gelistirilmis dokuman aramasi.

Birden fazla filtre ile dokuman arar.

Args:
    doc_type: kanun veya yonetmelik.
    search: Ad/mevzuat_adi icinde arama (ILIKE).
    kategori: Kategori filtresi.
    date_from: Baslangic tarihi (YYYY-MM-DD).
    date_to: Bitis tarihi (YYYY-MM-DD).
    page: Sayfa numarasi.
    page_size: Sayfa basina kayit.

Returns:
    Dict: {"documents": [...], "total": N, "page": N}.

Performance:
    ~50-200 ms; index'li sorgular.

**Calls:** `extend()`, `execute()`, `close()`, `_get_table()`, `join()`, `fetchone()`, `cursor()`, `fetchall()`, `_get_connection()`, `error()`

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`


## Class: `DocumentVersion`

Dokuman versiyon kaydi.

Her guncelleme isleminde otomatik olarak olusturulur.
Degisiklik gecmisini takip eder.

Attributes:
    version_id: Versiyon ID'si.
    document_id: Dokuman ID.
    doc_type: Dokuman tipi.
    changed_fields: Degisen alanlar listesi.
    changed_at: Degisiklik zamani (ISO 8601).
    changed_by: Degisikligi yapan (opsiyonel).

**Methods:** 1

### `DocumentVersion.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/document_manager.py` |
| **Line** | 93–102 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Imports:** `logging`, `os`, `sys`, `dataclasses.dataclass`, `typing.Any`, `psycopg2.sql`, `api.api_exceptions.DatabaseError`, `api.api_exceptions.NotFoundError`

