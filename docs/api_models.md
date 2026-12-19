# api_models.py
**Path:** `/home/gm/_rag_system_pro/api/api_models.py`
**Functions:** 0 | **Classes:** 20
**Chunks:** 23

---

## Imports

- `datetime.datetime`
- `pydantic.BaseModel`
- `pydantic.Field`
- `pydantic.field_validator`

## Class: `BaseResponse`

Tum API response'larinin temel yapisi.

Attributes:
    success: Islem basarili mi.
    message: Opsiyonel durum mesaji.
    timestamp: ISO 8601 formatinda response zamani.

**Methods:** 0

## Class: `DocumentCreateRequest`

Dokuman olusturma istegi.

Attributes:
    mevzuat_adi: Mevzuat adi.
    metin: Dokuman metni.
    kategori: Kategori.
    ad: Kisa ad.
    doc_type: Dokuman tipi (kanun/yonetmelik).

Security:
    metin alani max 10MB ile sinirlidir.

**Methods:** 1

### `DocumentCreateRequest.strip_strings()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_models.py` |
| **Line** | 272–274 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def strip_strings(cls, v: str) -> str:
```

String alanlarini temizle.

**Calls:** `strip()`, `field_validator()`

**Imports:** `datetime.datetime`, `pydantic.BaseModel`, `pydantic.Field`, `pydantic.field_validator`


## Class: `DocumentListResponse`

Dokuman listesi yanıtı.

**Methods:** 0

## Class: `DocumentResponse`

Dokuman yanıtı modeli.

**Methods:** 0

## Class: `DocumentUpdateRequest`

Dokuman guncelleme istegi.

Tum alanlar opsiyonel; sadece saglanan alanlar guncellenir.

**Methods:** 0

## Class: `FeedbackRequest`

Kullanici geri bildirim istegi (Faz 6).

**Methods:** 0

## Class: `HealthComponent`

Tek bilesen saglik durumu.

**Methods:** 0

## Class: `HealthResponse`

Saglik kontrolu yanıtı.

**Methods:** 0

## Class: `IngestRequest`

Ingestion baslatma istegi.

**Methods:** 0

## Class: `IngestResponse`

Ingestion yanıtı.

**Methods:** 0

## Class: `IngestStatusResponse`

Ingestion durum yanıtı.

**Methods:** 0

## Class: `MetricsResponse`

Metrik yanıtı.

**Methods:** 0

## Class: `RAGResponse`

RAG (Retrieve-Augmented Generation) yanıtı.

LLM'in kaynaklandırılmış yanıtı + kullanılan kaynaklar.

Attributes:
    answer: LLM'in yanıtı (kaynak atıfları içerir).
    sources: Kullanılan kaynaklar (doc_id, section_path, legal_refs).
    query: Orijinal kullanıcı sorgusu.
    total_chunks: Kullanılan chunk sayısı.
    elapsed_ms: Toplam geçen süre.

**Methods:** 0

## Class: `RAGSourceItem`

RAG yanıtındaki tek kaynak.

**Methods:** 0

## Class: `RegisterSourceRequest`

Yeni kaynak ekleme istegi.

DINAMIK KAYNAK YONETIMI:
Runtime'da yeni arama kaynagi eklemek icin.

**Methods:** 0

## Class: `SearchRequest`

Arama istegi modeli.

Attributes:
    query: Arama sorgusu (1-1000 karakter).
    doc_types: Dokuman tipi filtresi; None ise tumu.
    top_k: Donulecek sonuc sayisi (1-100).
    tenant_id: Tenant filtresi (opsiyonel).
    use_reranker: Cross-encoder rerank aktif mi.
    include_scores: Tum skorlari don (BM25, vector, RRF, rerank).

Security:
    query alani strip edilir; SQL injection riski yoktur
    (parameterized queries kullanilir).

**Methods:** 2

### `SearchRequest.strip_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_models.py` |
| **Line** | 86–91 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def strip_query(cls, v: str) -> str:
```

Sorgu metnini temizle (bas/son bosluklari kaldir).

**Calls:** `ValueError()`, `strip()`, `field_validator()`

**Imports:** `datetime.datetime`, `pydantic.BaseModel`, `pydantic.Field`, `pydantic.field_validator`


### `SearchRequest.validate_doc_types()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/api_models.py` |
| **Line** | 95–109 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def validate_doc_types(cls, v: list[str] | None) -> list[str] | None:
```

Dokuman tipi validasyonu.

DINAMIK KAYNAK DESTEGI:
Artik sabit validasyon yok; search_sources tablosundan
eklenen yeni kaynaklar da gecerli. Bos liste ve None
hepsi anlamina gelir.

**Calls:** `strip()`, `lower()`, `field_validator()`

**Imports:** `datetime.datetime`, `pydantic.BaseModel`, `pydantic.Field`, `pydantic.field_validator`


## Class: `SearchResponse`

Arama yanıtı modeli.

Attributes:
    query: Orjinal arama sorgusu.
    results: Arama sonuclari listesi.
    llm_context: LLM prompt formati.
    total_results: Toplam sonuc sayisi.
    elapsed_ms: Gecen sure (milisaniye).

**Methods:** 0

## Class: `SearchResultItem`

Tek arama sonucu modeli.

Attributes:
    doc_type: Dokuman tipi (kanun/yonetmelik).
    title: Dokuman basligi.
    section_path: Hiyerarsik yol.
    text: Chunk metni (kisaltilmis).
    final_score: Nihai skor (0-1).
    rrf_score: RRF birlestirme skoru.
    rerank_score: Cross-encoder skoru.
    bm25_score: BM25 FTS skoru.
    vector_score: Vektor benzerlik skoru.
    legal_refs: Hukuki atiflar.
    chunk_id: Qdrant nokta ID.

**Methods:** 0

## Class: `SearchSourceItem`

Tek arama kaynagi bilgisi.

DINAMIK KAYNAKLAR:
search_sources tablosundaki kaynaklar icin.

**Methods:** 0

## Class: `SearchSourcesResponse`

Kaynak listesi yaniti.

**Methods:** 0
