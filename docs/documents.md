# documents.py
**Path:** `/home/gm/_rag_system_pro/api/routes/documents.py`
**Functions:** 10 | **Classes:** 0
**Chunks:** 10

---

## Imports

- `api.api_dependencies.*`
- `api.api_exceptions.*`
- `api.api_models.*`
- `config.get_config`
- `document_manager.DocumentManager`
- `fastapi.APIRouter`
- `fastapi.HTTPException`
- `fastapi.Path`
- `fastapi.Query`
- `logging`
- `pipeline_orchestrator.OutboxManager`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `psycopg2.sql`
- `qdrant_manager.QdrantManager`
- `typing.Any`

## Functions

### `list_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 19–145 |
| **Type** | function |
| **Complexity** | 16 ⚠️ |
| **Called by** | `test_list_documents()` |

**Signature:**
```python
async def list_documents(
```

Dokuman listesi (sayfalama + filtre).

Args:
    doc_type: Dokuman tipi filtresi.
    page: Sayfa numarasi (1-bazli).
    page_size: Sayfa basina kayit.
    search: Ad icinde arama (ILIKE).

Returns:
    DocumentListResponse: Dokuman listesi ve toplam sayi.

Security:
    - search parametresi parameterized query ile islenir.
    - page_size max 500 ile sinirlidir.

**Calls:** `execute()`, `str()`, `fetchone()`, `get()`, `cursor()`, `fetchall()`, `error()`, `get_config()`, `connect()`, `DatabaseError()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `create_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 155–237 |
| **Type** | function |
| **Complexity** | 5  |

**Signature:**
```python
async def create_document(request: DocumentCreateRequest) -> DocumentResponse:
```

Yeni dokuman ekle.

Dokumani PostgreSQL'e ekler ve outbox'a kaydederek
otomatik embedding pipeline'ini tetikler.

Args:
    request: Dokuman olusturma istegi.

Returns:
    DocumentResponse: Olusturulan dokuman.

Raises:
    ValidationError: Gecersiz doc_type.
    DatabaseError: Veritabani hatasi.

Side Effects:
    - PostgreSQL'e INSERT yapar.
    - Outbox'a kayit ekler (async embedding).

**Calls:** `close()`, `Identifier()`, `OutboxManager()`, `connect()`, `DatabaseError()`, `commit()`, `fetchone()`, `post()`, `str()`, `error()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `advanced_document_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 246–302 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def advanced_document_search(
```

Gelismis dokuman aramasi.

Birden fazla filtre ile dokuman arar:
- Dokuman tipi (kanun/yonetmelik)
- Ad/mevzuat_adi icinde arama (ILIKE)
- Kategori filtresi
- Tarih araligi (olusturulma tarihi)

Args:
    doc_type: Dokuman tipi filtresi.
    search: Ad icinde arama.
    kategori: Kategori filtresi.
    date_from: Baslangic tarihi.
    date_to: Bitis tarihi.
    page: Sayfa numarasi.
    page_size: Sayfa basina kayit.

Returns:
    BaseResponse: Dokuman listesi ve toplam sayi.

Security:
    Tum

**Calls:** `str()`, `BaseResponse()`, `get()`, `error()`, `search_advanced()`, `Query()`, `DocumentManager()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `document_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 312–349 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def document_suggestions(
```

Dokuman adlari icin autocomplete onerileri.

Kanun ve yonetmelik adlarinda ILIKE arama yapar.

Args:
    q: Kullanicinin girdigi kismi metin (min 2 karakter).
    max_suggestions: Maksimum oneri sayisi.

Returns:
    BaseResponse: Oneri listesi.

Performance:
    ~50-100 ms.

Security:
    q parametresi parameterized query ile islenir.

**Calls:** `get_suggestions()`, `str()`, `BaseResponse()`, `get()`, `error()`, `len()`, `Query()`, `strip()`, `DocumentManager()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `get_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 358–417 |
| **Type** | function |
| **Complexity** | 5  |

**Signature:**
```python
async def get_document(
```

Dokuman detayini getir.

Args:
    doc_id: Dokuman ID (1-bazli).
    doc_type: Dokuman tipi (kanun/yonetmelik).

Returns:
    DocumentResponse: Dokuman detaylari.

Raises:
    NotFoundError: Dokuman bulunamazsa.

**Calls:** `execute()`, `fetchone()`, `NotFoundError()`, `str()`, `get()`, `cursor()`, `Identifier()`, `error()`, `get_config()`, `SQL()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `delete_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 426–493 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
async def delete_document(
```

Dokuman sil.

PostgreSQL'den ve Qdrant'tan siler.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.

Returns:
    BaseResponse: Silme sonucu.

Side Effects:
    - PostgreSQL'den DELETE.
    - Qdrant'tan ilgili chunk'lari sil.

**Calls:** `Identifier()`, `connect()`, `DatabaseError()`, `Query()`, `Path()`, `commit()`, `fetchone()`, `str()`, `error()`, `BaseResponse()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `update_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 506–568 |
| **Type** | function |
| **Complexity** | 9 ⚠️ |

**Signature:**
```python
async def update_document(
```

Dokuman guncelle.

Saglanan alanlari gunceller; saglanmayanlar dokunulmaz.
Metin degistiyse embedding otomatik yenilenir.

Args:
    doc_id: Dokuman ID.
    doc_type: kanun veya yonetmelik.
    request: Guncelleme istegi (tum alanlar opsiyonel).

Returns:
    BaseResponse: Guncelleme sonucu.

Side Effects:
    - Versiyon kaydi olusturulur.
    - Metin degistiyse Qdrant'tan silinip outbox'a eklenir.

**Calls:** `str()`, `BaseResponse()`, `update()`, `error()`, `append()`, `DatabaseError()`, `Query()`, `put()`, `Path()`, `DocumentManager()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `batch_create_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 578–623 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def batch_create_documents(
```

Toplu dokuman ekle.

Args:
    requests: Dokuman olusturma istekleri listesi.

Returns:
    BaseResponse: Islem ozeti.

Performance:
    ~300-500 ms (100 dokuman).

**Calls:** `post()`, `str()`, `BaseResponse()`, `batch_create()`, `error()`, `len()`, `DatabaseError()`, `DocumentManager()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `batch_delete_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 632–662 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def batch_delete_documents(
```

Toplu dokuman sil.

Args:
    ids: {"doc_id": int, "doc_type": str} dict listesi.
        Ornek: [{"doc_id": 1, "doc_type": "kanun"}, ...]

Returns:
    BaseResponse: Islem ozeti.

**Calls:** `str()`, `BaseResponse()`, `delete()`, `error()`, `len()`, `DatabaseError()`, `batch_delete()`, `DocumentManager()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`


### `document_versions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/documents.py` |
| **Line** | 671–704 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def document_versions(
```

Dokuman versiyon gecmisini getir.

Her guncelleme islemi otomatik versiyon kaydi olusturur.

Args:
    doc_id: Dokuman ID.
    doc_type: kanun veya yonetmelik.
    limit: Maksimum kayit sayisi.

Returns:
    BaseResponse: Versiyon listesi.

**Calls:** `str()`, `BaseResponse()`, `get()`, `error()`, `get_versions()`, `len()`, `to_dict()`, `Query()`, `Path()`, `DocumentManager()`

**Imports:** `logging`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.HTTPException`, `fastapi.Path`

