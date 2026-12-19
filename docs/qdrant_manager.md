# qdrant_manager.py
**Path:** `/home/gm/_rag_system_pro/qdrant_manager.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 26

---

## Imports

- `config.QdrantConfig`
- `config.get_config`
- `datetime.UTC`
- `datetime.datetime`
- `hashlib`
- `interfaces.VectorDBInterface`
- `logging`
- `numpy`
- `qdrant_client.QdrantClient`
- `qdrant_client.models`
- `qdrant_client.models.BinaryQuantization`
- `qdrant_client.models.BinaryQuantizationConfig`
- `qdrant_client.models.Distance`
- `qdrant_client.models.FieldCondition`
- `qdrant_client.models.Filter`
- `qdrant_client.models.HnswConfigDiff`
- `qdrant_client.models.MatchAny`
- `qdrant_client.models.MatchValue`
- `qdrant_client.models.OptimizersConfigDiff`
- `qdrant_client.models.PayloadSchemaType`
- `qdrant_client.models.PointStruct`
- `qdrant_client.models.ScalarQuantization`
- `qdrant_client.models.ScalarQuantizationConfig`
- `qdrant_client.models.ScalarType`
- `qdrant_client.models.VectorParams`
- `time`
- `typing.Any`
- `uuid`

## Functions

### `test_qdrant_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 1003–1101 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def test_qdrant_manager():
```

QdrantManager'i test et (Qdrant calisiyor olmali)

**Calls:** `enumerate()`, `get()`, `QdrantManager()`, `create_collection()`, `delete_collection()`, `norm()`, `FakeChunk()`, `randn()`, `connect()`, `tolist()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


## Class: `QdrantManager`

Qdrant vektor veritabani yoneticisi.

Ornek:
    qm = QdrantManager()
    qm.create_collection()  # Varsa sil, yeniden olustur
    qm.upsert_chunks(chunks, vectors)

**Methods:** 24

### `QdrantManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 86–94 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, config: QdrantConfig | None = None) -> None:
```

**Calls:** `info()`, `get_config()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 96–119 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_postgresql()`, `_connect()`, `_count_docs()`, `record_search()`, `_get_popular_suggestions()`, `_get_document_suggestions()`, `get_stats()`, `_connect()` |

**Signature:**
```python
def connect(self) -> bool:
```

Qdrant sunucusuna baglan

**Calls:** `error()`, `info()`, `QdrantClient()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 121–139 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __enter__(self) -> "QdrantManager":
```

Context manager giris; otomatik baglan.

Returns:
    QdrantManager: self (baglanti acilmis).

Kullanim:
    with QdrantManager() as qm:
        qm.upsert_chunks(...)
    # disconnect() otomatik cagrilir

Raises:
    RuntimeError: Qdrant'a baglanilamazsa.

**Calls:** `RuntimeError()`, `connect()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 141–152 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __exit__(self, exc_type, exc_val, exc_tb) -> None:
```

Context manager cikis; baglantiyi kapat.

Side Effects:
    disconnect() cagrilarak baglanti kapatilir.
    Exception varsa loglanir.

**Calls:** `getLogger()`, `error()`, `disconnect()`, `str()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.disconnect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 154–159 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_close_components()`, `_remove_from_qdrant()`, `close()`, `handle_search()`, `__exit__()`, `test_qdrant_manager()`, `close()`, `has_qdrant()` |

**Signature:**
```python
def disconnect(self):
```

Baglantiyi kapat

**Calls:** `close()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._ensure_connected()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 161–164 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `collection_exists()`, `create_collection()`, `finalize_bulk_ingest()`, `_create_payload_indexes()`, `delete_collection()`, `get_collection_info()`, `upsert_chunks()`, `search()` |

**Signature:**
```python
def _ensure_connected(self):
```

**Calls:** `connect()`, `ConnectionError()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.collection_exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 170–178 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `create_shadow_collection()`, `create_collection()`, `health()`, `test_step3_qdrant_upsert()`, `main()` |

**Signature:**
```python
def collection_exists(self) -> bool:
```

Koleksiyon var mi kontrol et

**Calls:** `get_collections()`, `error()`, `any()`, `_ensure_connected()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.create_collection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 180–307 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `create_shadow_collection()`, `create_collection()`, `test_qdrant_manager()`, `test_step3_qdrant_upsert()`, `main()`, `test_hnsw_tuning_parameters()`, `test_binary_quantization_enabled()`, `test_scalar_quantization_enabled_by_default()` |

**Signature:**
```python
def create_collection(
```

Koleksiyon olustur.

Args:
    recreate: True ise varsa sil yeniden olustur
    vector_size: Vektor boyutu (varsayilan: BGE-M3 -> 1024)
    lazy_index: True ise HNSW indeksleme KAPALI
    enable_colbert: True ise "colbert" named vector ekle (multivector)

**Calls:** `BinaryQuantization()`, `_create_payload_indexes()`, `delete_collection()`, `error()`, `SparseVectorParams()`, `MultiVectorConfig()`, `create_collection()`, `get_config()`, `collection_exists()`, `BinaryQuantizationConfig()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.finalize_bulk_ingest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 309–347 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def finalize_bulk_ingest(self) -> bool:
```

Toplu ingestion sonrası HNSW indekslemeyi aktif et.

Lazy indexing ile oluşturulmuş koleksiyonda, tüm veri
yüklendikten sonra bu metod çağrılır. HNSW indeksleme
tek seferde, optimize şekilde yapılır.

Returns:
    bool: Başarılı ise True.

**Calls:** `_ensure_connected()`, `update_collection()`, `error()`, `OptimizersConfigDiff()`, `info()`, `HnswConfigDiff()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._create_payload_indexes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 349–364 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `create_collection()`, `_ensure_indexes()` |

**Signature:**
```python
def _create_payload_indexes(self):
```

Payload alanlari icin index olustur (hizli filtreleme)

**Calls:** `str()`, `_ensure_connected()`, `items()`, `create_payload_index()`, `debug()`, `warning()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._ensure_indexes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 366–368 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `create_collection()` |

**Signature:**
```python
def _ensure_indexes(self):
```

Mevcut koleksiyonda indexlerin varligini dogrula

**Calls:** `_create_payload_indexes()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.delete_collection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 370–379 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `create_shadow_collection()`, `create_collection()`, `delete_collection()`, `test_qdrant_manager()` |

**Signature:**
```python
def delete_collection(self) -> bool:
```

Koleksiyonu sil

**Calls:** `delete_collection()`, `error()`, `info()`, `_ensure_connected()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.get_collection_info()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 381–419 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_stats()`, `health()`, `test_qdrant_manager()` |

**Signature:**
```python
def get_collection_info(self) -> dict[str, Any]:
```

Koleksiyon metadata ve istatistiklerini dondurur.

Args:
    None

Returns:
    Dict[str, Any]: Koleksiyon bilgileri iceren sozluk:
        - name (str): Koleksiyon adi (config'den alinir, vector_size'dan degil)
        - vector_size (int): Vektor boyutu (BGE-M3 -> 1024)
        - distance (str): Mesafe metodu (Cosine)
        - points_count (int): Toplam nokta sayisi
        - indexed_vectors_count (int): Indekslenmis vektor sayisi
        - status (str): Koleksiyon durumu

Raises:
    Connecti

**Calls:** `error()`, `str()`, `get_collection()`, `_ensure_connected()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._chunk_to_payload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 425–483 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `upsert_chunks()` |

**Signature:**
```python
def _chunk_to_payload(self, chunk: Any, chunk_index: int, total_chunks: int, embedding_version: str = "bge-m3-v1") -> dict[str, Any]:
```

Chunk objesini Qdrant payload formatina cevir.

semantic_chunker.Chunk objesi bekler.

**Calls:** `str()`, `sha256()`, `hasattr()`, `get()`, `encode()`, `hexdigest()`, `isoformat()`, `now()`, `to_dict()`, `_get_tenant_id()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._get_tenant_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 485–497 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `_chunk_to_payload()` |

**Signature:**
```python
def _get_tenant_id(self, doc_type: str) -> str:
```

Dokuman tipinden tenant ID uret

**Calls:** `lower()`, `strip()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._generate_point_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 499–505 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `upsert_chunks()` |

**Signature:**
```python
def _generate_point_id(self, doc_id: str, chunk_index: int) -> str:
```

Deterministic point ID uret (Valid UUID formati)

**Calls:** `UUID()`, `str()`, `encode()`, `md5()`, `hexdigest()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.upsert_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 507–633 |
| **Type** | method |
| **Complexity** | 16 ⚠️ |
| **Called by** | `test_qdrant_manager()`, `_process_document()`, `_flush_gpu_batch()`, `test_step3_qdrant_upsert()`, `main()` |

**Signature:**
```python
def upsert_chunks(
```

Chunk ve embedding'leri Qdrant'a batch upsert et.

Args:
    chunks: semantic_chunker.Chunk listesi
    vectors: (N, 1024) dense embedding matrisi
    embedding_version: Embedding versiyonu
    batch_size: Qdrant upsert batch boyutu
    colbert_vectors: ColBERT token matrisleri [N, T_i, 1024] (Faz 2+)
    sparse_vectors: Sparse/lexical vektörler (Faz 2+)
    parent_texts: Parent chunk metinleri (Faz 3+, payload'a eklenir)
    
Returns:
    {"success": True/False, "inserted": N, "failed": N, "err

**Calls:** `sleep()`, `append()`, `str()`, `min()`, `ValueError()`, `error()`, `getattr()`, `len()`, `range()`, `upsert()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 639–699 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(
```

Vektor arama.

Args:
    query_vector: (1024,) boyutlu sorgu vektoru
    top_k: Donulecek sonuc sayisi
    tenant_id: Tenant filtresi (yargitay/danistay/kanun/yonetmelik)
    doc_type: Dokuman tipi filtresi
    doc_id: Belirli dokuman icinde ara
    ef_search: HNSW arama derinligi (daha yuksek = daha dogru, daha yavas)

Returns:
    [{"id": ..., "score": ..., "payload": {...}}, ...]

**Calls:** `_ensure_connected()`, `error()`, `_build_filter()`, `float()`, `query_points()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.search_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 701–754 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_qdrant_search_batch_requires_tenant()` |

**Signature:**
```python
def search_batch(
```

Batch vektor arama.

Args:
    query_vectors: [(1024,), ...] sorgu vektorleri
    top_k: Her sorgu icin donulecek sonuc sayisi
    
Returns:
    [[{"id": ..., "score": ..., "payload": {...}}, ...], ...]

**Calls:** `_ensure_connected()`, `query_batch_points()`, `error()`, `_build_filter()`, `float()`, `QueryRequest()`, `QueryRequestBatch()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager._build_filter()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 756–809 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `search()`, `search_batch()`, `get_stats()`, `scroll_all()`, `delete_by_doc_id()` |

**Signature:**
```python
def _build_filter(
```

Qdrant filtre olustur

**Calls:** `get()`, `Filter()`, `MatchValue()`, `FieldCondition()`, `append()`, `MatchAny()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 815–850 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

Koleksiyon istatistikleri

**Calls:** `count()`, `str()`, `_ensure_connected()`, `get()`, `error()`, `_build_filter()`, `keys()`, `get_collection_info()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.scroll_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 852–892 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_sample_vectors()`, `_fetch_qdrant_docs()` |

**Signature:**
```python
def scroll_all(
```

Tüm noktalari iterate et (backup/migration icin).

Usage:
    for batch in qm.scroll_all(tenant_id="kanun"):
        process(batch)

**Calls:** `scroll()`, `_ensure_connected()`, `_build_filter()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.delete_by_doc_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 894–928 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_remove_from_qdrant()`, `run()` |

**Signature:**
```python
def delete_by_doc_id(self, doc_id: str) -> int:
```

Belirli dokumana ait tum chunk'lari sil.

Returns:
    Silinen nokta sayisi

**Calls:** `count()`, `_ensure_connected()`, `delete()`, `error()`, `Filter()`, `MatchValue()`, `_build_filter()`, `FieldCondition()`, `info()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`


### `QdrantManager.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/qdrant_manager.py` |
| **Line** | 934–996 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Qdrant saglik durumunu kontrol et.

Baglanti, koleksiyon varligi ve temel istatistikleri kontrol eder.

Returns:
    Dict:
        - status: "ok" | "warning" | "critical"
        - component: "QdrantManager"
        - message: Aciklama
        - (opsiyonel) collection_name, points_count, version

Performance:
    ~10-50ms; Qdrant API cagrisi icerir.

Side Effects:
    Baglanti yoksa otomatik connect() denemesi yapmaz;
    mevcut baglanti durumunu raporlar.

**Calls:** `type()`, `str()`, `get()`, `collection_exists()`, `get_collection_info()`, `info()`

**Imports:** `logging`, `time`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `numpy`, `config.QdrantConfig`, `config.get_config`

