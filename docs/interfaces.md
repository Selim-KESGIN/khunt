# interfaces.py
**Path:** `/home/gm/_rag_system_pro/interfaces.py`
**Functions:** 0 | **Classes:** 7
**Chunks:** 35

---

## Imports

- `numpy`
- `typing.Any`
- `typing.Protocol`
- `typing.runtime_checkable`

## Class: `ChunkerInterface`

Chunker arayuzu: dokuman -> parcalara ayirma.

Semantic chunking (anlamli parcalar) veya sabit boyutlu
chunking kullanabilir. Cagrilar ayni; implementasyon farkli.

Ornek:
    chunker: ChunkerInterface = SemanticChunker()  # veya FixedSizeChunker()
    chunks = chunker.chunk_document(metin, doc_id, doc_type)

**Methods:** 1

### `ChunkerInterface.chunk_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 112–130 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `main()`, `chunk_batch()`, `chunk_document()`, `test_chunker()`, `_process_document()`, `_chunk_single_doc()`, `test_step1_chunking()`, `main()` |

**Signature:**
```python
def chunk_document(
```

Dokumani chunk'lara ayir.

Args:
    text: Tam dokuman metni.
    doc_id: Dokuman kimligi ("kanun_1739").
    doc_type: Dokuman tipi ("kanun", "yargitay_karar", ...).
    title: Dokuman basligi.

Returns:
    List[Chunk]: Her chunk dokumanin anlamli bir parcasi.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


## Class: `EmbedderInterface`

Embedder arayuzu: metin -> vektor donusumu.

Tum embedding modelleri (BGE-M3, E5, vs.) bu arayuzu
implemente eder. Disaridan kullanan kod hangi model
oldugunu bilmez; sadece bu metodlari cagirir.

Ornek:
    embedder: EmbedderInterface = BGE3Embedder()  # veya E5Embedder()
    vector = embedder.encode_single("sorgu metni", is_query=True)
    vectors = embedder.encode_documents(["doc1", "doc2"])

**Methods:** 4

### `EmbedderInterface.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 55–66 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

Tek metni vektore donustur.

Args:
    text: Metin (sorgu veya dokuman parcasi).
    is_query: True ise sorgu embedding'i; pooling stratejisi
              farkli olabilir (BGE-M3: [CLS] vs mean pooling).

Returns:
    np.ndarray: Boyut (D_MODEL,) -> (1024,) BGE-M3 icin.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `EmbedderInterface.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 68–85 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(
```

Birden fazla dokumani batch halinde embed et.

GPU/CPU icin batch halinde islem; her batch'te
bellek yonetimi yapilir.

Args:
    texts: Dokuman metinleri listesi.
    batch_size: GPU bellegine gore ayarlanir (varsayilan 32).

Returns:
    np.ndarray: Boyut (N, D_MODEL) -> (N, 1024).

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `EmbedderInterface.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 87–89 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

GPU bellegini temizle. Kritik: CUDA OOM onleme.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `EmbedderInterface.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 91–93 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Embedder saglik durumu.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


## Class: `HealthCheckable`

Saglik kontrolu yapilabilir arayuz.

Tum kritik bilesenler (DB, embedder, LLM) bu arayuzu
implemente eder; health check endpoint hepsini cagirir.

**Methods:** 1

### `HealthCheckable.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 307–318 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Saglik durumunu dondur.

Returns:
    {
        "status": "ok" | "warning" | "critical",
        "component": str,
        "details": { ... },
        "latency_ms": float,
    }

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


## Class: `MockEmbedder`

Test icin hizli embedder; GPU gerektirmez.

Gercek BGE3Embedder yerine testlerde kullanilir.
3 sn -> 1 ms; deterministik cikti.

Ornek:
    embedder = MockEmbedder()
    v = embedder.encode_single("test")  # (1024,) vektor

**Methods:** 5

### `MockEmbedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 338–339 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, seed: int = 42):
```

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `MockEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 341–344 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

Deterministik pseudo-random vektor.

**Calls:** `randn()`, `astype()`, `hash()`, `seed()`

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `MockEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 346–352 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(
```

Batch vektor; her metin farkli seed ile.

**Calls:** `encode_single()`, `array()`

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `MockEmbedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 354–355 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `MockEmbedder.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 357–358 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


## Class: `SearchConnector`

Dinamik arama kaynagi connector'u.

Yeni bir kaynak eklemek icin bu arayuzu implemente eden
bir class yazilir ve kayit edilir. Sistem otomatik olarak
tum kaynaklardan arama yapar.

Ornek kullanim:
    connector = PostgresConnector(
        source_name="İBB Meclis Kararları",
        table_name="ibb_meclis_kararlari",
        search_columns=["konu", "karar_metni"],
    )
    search_engine.register_connector(connector)

**Methods:** 6

### `SearchConnector.source_name()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 189–191 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def source_name(self) -> str:
```

Kaynak adi ("Yargıtay Kararları", "OECD Mevzuatı").

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchConnector.doc_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 194–196 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def doc_type(self) -> str:
```

Bu kaynaktaki dokuman tipi ("yargitay_karar", "oecd_doc").

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchConnector.tenant_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 199–201 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def tenant_id(self) -> str:
```

Qdrant tenant ID.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchConnector.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 203–222 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(self, query: str, top_k: int = 10) -> list[dict[str, Any]]:
```

Bu kaynakta arama yap.

Args:
    query: Arama sorgusu.
    top_k: Max sonuc sayisi.

Returns:
    SearchResult listesi; her biri:
    {
        "id": str,
        "doc_id": str,
        "doc_type": str,
        "title": str,
        "text": str,
        "score": float,
        "source": str,  # connector.source_name
    }

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchConnector.list_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 224–226 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_list_documents()` |

**Signature:**
```python
def list_documents(self, limit: int = 100) -> list[dict[str, Any]]:
```

Bu kaynaktaki dokumanlari listele.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchConnector.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 228–230 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, str]:
```

Connector saglik durumu.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


## Class: `SearchSourceRegistry`

Arama kaynagi kayit defteri.

Runtime'da yeni kaynak eklenip cikarilabilir. Tum
connector'lar burada tutulur; HybridSearchEngine bu
registry'den okuyarak tum kaynaklardan arama yapar.

Thread-safe; tek instance (singleton) kullanilir.

Kullanim:
    registry = SearchSourceRegistry()
    registry.register(PostgresConnector(...))
    registry.register(FileSystemConnector(...))

    # Tum kaynaklarda ara
    for connector in registry.get_active_connectors():
        results = connector.search(query

**Methods:** 7

### `SearchSourceRegistry.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 256–258 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchSourceRegistry.register()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 260–265 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `register_all_documents()`, `test_register_and_get()`, `test_unregister()`, `test_get_active_connectors()`, `test_list_sources()`, `registry()`, `create_document()` |

**Signature:**
```python
def register(self, connector: SearchConnector) -> None:
```

Yeni connector kaydet.

Ayni isimde varsa uzerine yazar (update).

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchSourceRegistry.unregister()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 267–269 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_unregister()` |

**Signature:**
```python
def unregister(self, source_name: str) -> None:
```

Connector kaydini sil.

**Calls:** `pop()`

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchSourceRegistry.get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 271–273 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `get_critical()`, `get_warnings()`, `_fetch_secret()`, `get_queue_status()`, `allow_ingest()`, `_get_tokens()`, `get_dynamic_batch_size()` |

**Signature:**
```python
def get(self, source_name: str) -> SearchConnector | None:
```

Isme gore connector getir.

**Calls:** `get()`

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchSourceRegistry.get_active_connectors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 275–277 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_get_active_connectors()` |

**Signature:**
```python
def get_active_connectors(self) -> list[SearchConnector]:
```

Aktif tum connector'lari dondur.

**Calls:** `values()`, `list()`

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchSourceRegistry.list_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 279–288 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_list_sources()` |

**Signature:**
```python
def list_sources(self) -> list[dict[str, str]]:
```

Kayitli kaynaklarin listesi.

**Calls:** `values()`

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `SearchSourceRegistry.has_source()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 290–292 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_unregister()` |

**Signature:**
```python
def has_source(self, source_name: str) -> bool:
```

Kaynak kayitli mi?

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


## Class: `VectorDBInterface`

Vektor veritabani arayuzu: Qdrant, Milvus, vb.

**Methods:** 4

### `VectorDBInterface.upsert_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 141–147 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_qdrant_manager()`, `_process_document()`, `_flush_gpu_batch()`, `test_step3_qdrant_upsert()`, `main()` |

**Signature:**
```python
def upsert_chunks(
```

Chunk'lari vektorleriyle birlikte kaydet.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `VectorDBInterface.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 149–156 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(
```

Vektor arama.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `VectorDBInterface.connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 158–160 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `_connect()`, `_count_docs()`, `record_search()`, `_get_popular_suggestions()`, `_get_document_suggestions()`, `get_stats()`, `_connect()` |

**Signature:**
```python
def connect(self) -> bool:
```

Baglanti kur.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`


### `VectorDBInterface.disconnect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/interfaces.py` |
| **Line** | 162–164 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_close_components()`, `_remove_from_qdrant()`, `close()`, `handle_search()`, `__exit__()`, `test_qdrant_manager()`, `close()`, `has_qdrant()` |

**Signature:**
```python
def disconnect(self) -> None:
```

Baglantiyi kapat.

**Imports:** `typing.Any`, `typing.Protocol`, `typing.runtime_checkable`, `numpy`

