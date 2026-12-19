# pipeline_orchestrator.py
**Path:** `/home/gm/_rag_system_pro/pipeline_orchestrator.py`
**Functions:** 1 | **Classes:** 5
**Chunks:** 48

---

## Imports

- `async_pipeline.AsyncEmbeddingPipeline`
- `asyncio`
- `bge_embedder.BGE3Embedder`
- `colbert_index.ColBERTCompressor`
- `concurrent.futures.ThreadPoolExecutor`
- `concurrent.futures.as_completed`
- `config.get_config`
- `data_sources.DocumentSource`
- `data_sources.PooledConnectionManager`
- `dataclasses.asdict`
- `dataclasses.dataclass`
- `datetime.UTC`
- `datetime.datetime`
- `embedder_factory.EmbedderFactory`
- `graph_manager.Neo4jManager`
- `hybrid_search.HybridSearchEngine`
- `json`
- `logging`
- `os`
- `pathlib.Path`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `qdrant_manager.QdrantManager`
- `ram_monitor.RAMMonitor`
- `semantic_chunker.ParentChildChunker`
- `semantic_chunker.SemanticChunker`
- `signal`
- `sys`
- `threading`
- `time`

## Functions

### `test_pipeline()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1697–1750 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def test_pipeline():
```

Pipeline'i test et

**Calls:** `Checkpoint()`, `get_config()`, `CheckpointManager()`, `AssertionError()`, `len()`, `load()`, `print()`, `HybridSearchEngine()`, `_reciprocal_rank_fusion()`, `save()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


## Class: `Checkpoint`

Checkpoint verisi

**Methods:** 0

## Class: `CheckpointManager`

Checkpoint dosya ve PostgreSQL tabanli durum yonetimi

**Methods:** 4

### `CheckpointManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 79–83 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, checkpoint_dir: str | None = None) -> None:
```

**Calls:** `mkdir()`, `Path()`, `get_config()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `CheckpointManager.save()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 85–95 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `test_pipeline()`, `_ensure_precompiled()` |

**Signature:**
```python
def save(self, cp: Checkpoint) -> None:
```

Checkpoint kaydet

**Calls:** `asdict()`, `open()`, `replace()`, `isoformat()`, `now()`, `debug()`, `with_suffix()`, `dump()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `CheckpointManager.load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 97–108 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `export_bge_onnx()`, `load()`, `get_resume_point()`, `run()`, `get_stats()`, `test_pipeline()`, `_load_tokenizer()`, `run_evaluation()` |

**Signature:**
```python
def load(self) -> Checkpoint | None:
```

Checkpoint yukle

**Calls:** `Checkpoint()`, `exists()`, `error()`, `open()`, `load()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `CheckpointManager.get_resume_point()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 110–118 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def get_resume_point(self) -> dict[str, str] | None:
```

Devam noktasi bilgisini dondur

**Calls:** `load()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


## Class: `DLQManager`

Dead Letter Queue: Maksimum retry asan dokumanlar icin.
Ayri tabloda tutulur, manuel mudahale gerektirir.

**Methods:** 7

### `DLQManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 481–486 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, dsn: str | None = None) -> None:
```

**Calls:** `_connect()`, `get_config()`, `_ensure_table()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `DLQManager._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 488–496 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `publish_event()`, `poll_pending_events()`, `mark_published()`, `mark_failed()` |

**Signature:**
```python
def _connect(self) -> None:
```

**Calls:** `connect()`, `Error()`, `type()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `DLQManager._ensure_table()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 498–521 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()` |

**Signature:**
```python
def _ensure_table(self):
```

**Calls:** `execute()`, `commit()`, `cursor()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `DLQManager.add()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 523–542 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_filtered_doc_ids()`, `get_suggestions_with_meta()`, `handle_websocket()`, `_ingest_to_neo4j()`, `_assemble_batch_results()`, `_process_batch()`, `_extract_query_tokens()`, `_structural_search()` |

**Signature:**
```python
def add(self, doc_id: str, doc_type: str, source_table: str, error: str, stack: str = ""):
```

DLQ'ya dokuman ekle

**Calls:** `execute()`, `cursor()`, `error()`, `commit()`, `rollback()`, `warning()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `DLQManager.get_unresolved()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 544–560 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `check_dlq()`, `get_stats()`, `get_ingestion_stats()` |

**Signature:**
```python
def get_unresolved(self, limit: int = 100) -> list[dict]:
```

Cozulmemis DLQ kayitlari

**Calls:** `execute()`, `fetchall()`, `error()`, `cursor()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `DLQManager.resolve()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 562–576 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `main()`, `main()` |

**Signature:**
```python
def resolve(self, doc_id: str, doc_type: str, notes: str = ""):
```

DLQ kaydini cozuldu olarak isaretle

**Calls:** `execute()`, `cursor()`, `error()`, `commit()`, `rollback()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `DLQManager.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 578–592 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

PostgreSQL baglantisini kapat.

DLQManager ile iliskili baglantiyi guvenli sekilde kapatir.
Idempotent: baglanti zaten kapaliysa hicbir sey yapmaz.

Side Effects:
    self.conn kapatilir ve None yapilir.

Raises:
    None; hata durumunda sessizce gecilir.

**Calls:** `close()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


## Class: `EmbeddingPipeline`

Ana embedding pipeline orkestratori.

Kullanim:
    pipeline = EmbeddingPipeline()
    
    # 1. Outbox'u kaynaklardan doldur
    pipeline.register_all_documents()
    
    # 2. Embedding islemini baslat
    pipeline.run(doc_type="kanun")  # Sadece kanunlar
    pipeline.run()  # Tum dokumanlar
    
    # 3. DLQ'yu kontrol et
    pipeline.check_dlq()

**Methods:** 18

### `EmbeddingPipeline.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 620–702 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `OutboxManager()`, `ParentChildChunker()`, `DLQManager()`, `ColBERTCompressor()`, `recover_zombie_records()`, `isinstance()`, `PooledConnectionManager()`, `max()`, `DocumentSource()`, `Checkpoint()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._signal_handler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 704–707 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def _signal_handler(self, signum, frame):
```

Graceful shutdown

**Calls:** `warning()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.register_all_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 709–747 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `handle_ingest()` |

**Signature:**
```python
def register_all_documents(self) -> dict[str, int]:
```

PostgreSQL'deki tum dokumanlari outbox'a kaydet.
Idempotent - tekrar calistirilabilir.
3.2: Yargitay ve Danistay kararlari da dahil.

**Calls:** `stream_yargitay_kararlari()`, `stream_yonetmelikler()`, `register()`, `stream_kanunlar()`, `info()`, `stream_danistay_kararlari()`, `warning()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._process_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 749–840 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `_process_doc_with_fetch()`, `_process_batch()` |

**Signature:**
```python
def _process_document(self, doc: dict[str, Any]) -> dict[str, Any]:
```

Tek dokumani isle: chunk -> embed -> qdrant.

Returns:
    {"success": bool, "chunks": N, "error": str}

**Calls:** `compress()`, `str()`, `hasattr()`, `get()`, `info()`, `format_exc()`, `chunk_document()`, `error()`, `encode_documents()`, `time()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._chunk_single_doc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 842–911 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def _chunk_single_doc(
```

Tek dokumani fetch et ve chunk et; embedding/upsert yapmaz.

ThreadPoolExecutor icin thread-safe chunking metodu.
Her thread ayri chunker instance'i kullanir.

Args:
    item: Outbox item'i (doc_id, doc_type, source_table).

Returns:
    {"doc_id": str, "doc_type": str, "success": bool,
     "chunks": List[Chunk], "error": str|None}

Thread-Safety:
    Chunker instance'i metod icinde olusturulur;
    diger thread'lerle paylasilmaz.

**Calls:** `str()`, `get()`, `error()`, `strip()`, `len()`, `chunk_document()`, `fetch_document()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._ingest_to_neo4j()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 913–944 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |
| **Called by** | `_flush_gpu_batch()` |

**Signature:**
```python
def _ingest_to_neo4j(self, chunks: list[Any]) -> None:
```

FAZ 7: Neo4j graph ingestion for legal reference relationships.

**Calls:** `error()`, `items()`, `execute_write()`, `lower()`, `set()`, `add()`, `Neo4jManager()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._flush_gpu_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 946–1005 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `_process_batch_parallel()` |

**Signature:**
```python
def _flush_gpu_batch(
```

GPU embed + Qdrant upsert + Neo4j for buffered chunks.

Returns: (batch_results, embed_time, upsert_time, chunk_count)

**Calls:** `str()`, `get()`, `info()`, `_ingest_to_neo4j()`, `error()`, `encode_documents()`, `items()`, `append()`, `time()`, `len()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._assemble_batch_results()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1008–1025 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `_process_batch_parallel()` |

**Signature:**
```python
def _assemble_batch_results(
```

Merge GPU batch results with error/empty doc entries.

**Calls:** `get()`, `items()`, `set()`, `append()`, `add()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._process_batch_parallel()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1027–1121 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `_process_batch()` |

**Signature:**
```python
def _process_batch_parallel(
```

GPU-CPU overlap: ThreadPool chunking + streaming GPU embed/upsert.

Asama 1 (Paralel CPU): ThreadPoolExecutor ile dokuman fetch + chunk.
Asama 2 (Stream GPU): Buffer dolunca GPU embed + Qdrant upsert.
GPU-CPU Overlap: chunking devam ederken GPU embedding paralel calisir.

**Calls:** `get()`, `as_completed()`, `_assemble_batch_results()`, `_flush_gpu_batch()`, `Lock()`, `result()`, `str()`, `min()`, `error()`, `getattr()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._process_doc_with_fetch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1123–1149 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_process_batch_parallel()` |

**Signature:**
```python
def _process_doc_with_fetch(
```

Tek dokumani fetch + process ile isle.

ThreadPoolExecutor'dan cagrildiginda tek bir dokumanin
tam akisini yonetir: fetch -> process.

Args:
    item: Outbox item'i (doc_id, doc_type, source_table).

Returns:
    _process_document sonucu.

**Calls:** `_process_document()`, `fetch_document()`, `mark_failed()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline._process_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1151–1237 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |

**Signature:**
```python
def _process_batch(
```

Bir batch outbox item'ini isle.

P2-13: Streaming pipeline'in batch isleme merkezi.
Her batch icin: outbox start -> fetch -> process -> outbox update.

Args:
    items: Islenecek outbox item listesi.
    max_workers: Paralel worker sayisi (1=seri).

Returns:
    Dict: processed, total_chunks, failed, dlq_count, last_doc_id, last_doc_type.

Side Effects:
    Outbox durumu guncellenir; checkpoint kaydedilebilir.

**Calls:** `_process_document()`, `get()`, `add()`, `zip()`, `mark_completed()`, `_process_batch_parallel()`, `append()`, `mark_failed()`, `len()`, `start_processing()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.run()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1239–1491 |
| **Type** | method |
| **Complexity** | 34 ⚠️ |
| **Called by** | `handle_ingest()`, `main()`, `run_shadow_index()`, `_encode_single()`, `run()`, `setup_schema()`, `execute_write()`, `execute_read()` |

**Signature:**
```python
def run(
```

Embedding pipeline calistir.

Args:
    doc_type: 'kanun', 'yonetmelik', veya None (hepsi)
    max_docs: Max islenecek dokuman (test icin)
    max_workers: Paralel worker sayisi (P1-3).
                 0 veya 1: seri (varsayilan).
                 >1: ThreadPoolExecutor ile paralel chunking.
    async_mode: True ise AsyncEmbeddingPipeline kullanilir.
                I/O-bound islemler async/await ile paralel calisir.
                Cevre degiskeni: PIPELINE_ASYNC=true (override).

Returns:

**Calls:** `is_high()`, `hasattr()`, `get()`, `int()`, `iter()`, `encode_documents()`, `stream_pending()`, `connect()`, `load()`, `sleep()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.check_dlq()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1495–1509 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `handle_ingest()` |

**Signature:**
```python
def check_dlq(self) -> list[dict]:
```

DLQ'daki cozulmemis kayitlari listele

**Calls:** `warning()`, `info()`, `len()`, `get_unresolved()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1511–1522 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

Tum sistem istatistikleri

**Calls:** `asdict()`, `Checkpoint()`, `count_all()`, `len()`, `load()`, `get_unresolved()`, `get_stats()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1524–1640 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Pipeline saglik durumunu kontrol et.

Alt bilesenlerin (embedder, chunker, qdrant) saglik durumunu
toplar; ayrica outbox ve DLQ istatistiklerini kontrol eder.

Returns:
    Dict:
        - status: "ok" | "warning" | "critical"
        - component: "EmbeddingPipeline"
        - message: Ozet aciklama
        - subcomponents: Alt bilesenlerin saglik durumlari
        - (opsiyonel) outbox_pending, dlq_count

Performance:
    Alt bilesen sayisina bagli; tipik 50-200ms.

Side Effects:
    Baglanti ac

**Calls:** `get_memory_stats()`, `type()`, `str()`, `get()`, `health()`, `values()`, `sum()`, `upper()`, `get_stats()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1646–1657 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self):
```

Context manager giris: pipeline'i hazirla.

Kullanim:
    with EmbeddingPipeline() as pipeline:
        pipeline.run()
    # close() otomatik cagriliir

Returns:
    EmbeddingPipeline instance (self).

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1659–1676 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __exit__(self, exc_type, exc_val, exc_tb):
```

Context manager cikis: kaynaklari temizle.

Args:
    exc_type: Exception tipi (varsa).
    exc_val: Exception degeri (varsa).
    exc_tb: Exception traceback (varsa).

Side Effects:
    close() cagrilarak tum kaynaklar temizlenir.
    Exception varsa loglanir ama yeniden firlatilir
    (close() cagrisini engellemez).

**Calls:** `error()`, `str()`, `close()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `EmbeddingPipeline.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 1678–1690 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self):
```

Tum kaynaklari temizle.

Side Effects:
    - Qdrant baglantisi kesilir.
    - PostgreSQL baglantilari (outbox, dlq) kapatilir.
    - Embedder modeli bellekten kaldirilir.

**Calls:** `unload()`, `disconnect()`, `close()`, `info()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


## Class: `OutboxManager`

Outbox Pattern: Given-saga transaction.

Her embedding islemi once outbox'a kaydedilir, sonra islenir.
Bu sayede:
- Islem durumu izlenebilir
- Crash sonrasi hangi dokumanin kaldigi bilinir
- Idempotent islem (tekrar islemeyi engeller)

**Methods:** 12

### `OutboxManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 139–144 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, dsn: str | None = None) -> None:
```

**Calls:** `_connect()`, `get_config()`, `_ensure_table()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 146–161 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `publish_event()`, `poll_pending_events()`, `mark_published()`, `mark_failed()` |

**Signature:**
```python
def _connect(self) -> None:
```

**Calls:** `connect()`, `type()`, `Error()`, `get_config()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager._ensure_table()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 163–194 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()` |

**Signature:**
```python
def _ensure_table(self):
```

Outbox tablosunu olustur (yoksa)

**Calls:** `execute()`, `commit()`, `cursor()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.register()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 196–212 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `register_all_documents()`, `test_register_and_get()`, `test_unregister()`, `test_get_active_connectors()`, `test_list_sources()`, `registry()`, `create_document()` |

**Signature:**
```python
def register(self, doc_id: str, doc_type: str, source_table: str) -> bool:
```

Dokumani outbox'a kaydet (idempotent)

**Calls:** `execute()`, `cursor()`, `error()`, `commit()`, `rollback()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.start_processing()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 214–230 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_process_batch()` |

**Signature:**
```python
def start_processing(self, doc_id: str, doc_type: str) -> bool:
```

Islem basladigini isaretle

**Calls:** `execute()`, `cursor()`, `error()`, `commit()`, `rollback()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.mark_completed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 232–259 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_process_batch()`, `run()` |

**Signature:**
```python
def mark_completed(
```

Islem tamamlandigini isaretle

**Calls:** `execute()`, `cursor()`, `error()`, `commit()`, `rollback()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.mark_failed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 261–288 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_process_doc_with_fetch()`, `_process_batch()`, `test_mark_failed()` |

**Signature:**
```python
def mark_failed(
```

Islem basarisiz oldu, DLQ icin isaretle

**Calls:** `execute()`, `str()`, `cursor()`, `error()`, `commit()`, `rollback()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.get_pending()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 290–323 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `run()`, `test_wal_integration_simulated()` |

**Signature:**
```python
def get_pending(
```

Bekleyen dokumanlari getir

**Calls:** `execute()`, `fetchall()`, `error()`, `cursor()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.stream_pending()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 325–400 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `run()` |

**Signature:**
```python
def stream_pending(
```

Bekleyen dokumanlari cursor-based stream et (P2-13).

Bu metod ayri bir baglanti kullanarak tum sonuclari memory'e
almadan batch batch dondurur. Ayri baglanti kullanilmasi,
stream sirasinda outbox guncelleme (mark_completed/mark_failed)
islemlerinin ayni baglantiyi bozmasini onler (P0-3 fix).

Args:
    doc_type: Filtrelenecek dokuman tipi; None ise hepsi.
    batch_size: Her fetch'te alinacak kayit sayisi.

Yields:
    Dict: doc_id, doc_type, source_table, retry_count iceren
          outbox ka

**Calls:** `execute()`, `close()`, `cursor()`, `error()`, `get_config()`, `connect()`, `debug()`, `fetchmany()`, `dict()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 402–422 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, int]:
```

Outbox istatistikleri

**Calls:** `execute()`, `fetchone()`, `cursor()`, `error()`, `dict()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 424–438 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

PostgreSQL baglantisini kapat.

OutboxManager ile iliskili baglantiyi guvenli sekilde kapatir.
Idempotent: baglanti zaten kapaliysa hicbir sey yapmaz.

Side Effects:
    self.conn kapatilir ve None yapilir.

Raises:
    None; hata durumunda sessizce gecilir.

**Calls:** `close()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`


### `OutboxManager.recover_zombie_records()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/pipeline_orchestrator.py` |
| **Line** | 440–468 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()` |

**Signature:**
```python
def recover_zombie_records(self, timeout_hours: int = 1) -> int:
```

Gereğinden uzun süre 'processing' durumunda kalan (zombi) kayıtları
'pending' durumuna çeker (Auto-Recovery).

Args:
    timeout_hours: Kaydın zombi sayılması için geçmesi gereken saat.

Returns:
    Kurtarılan kayıt sayısı.

**Calls:** `execute()`, `cursor()`, `error()`, `commit()`, `rollback()`, `warning()`

**Imports:** `json`, `logging`, `os`, `signal`, `sys`, `time`, `traceback`, `concurrent.futures.ThreadPoolExecutor`

