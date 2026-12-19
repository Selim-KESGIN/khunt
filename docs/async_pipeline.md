# async_pipeline.py
**Path:** `/home/gm/_rag_system_pro/async_pipeline.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 20

---

## Imports

- `asyncio`
- `collections.abc.AsyncIterator`
- `config.get_config`
- `data_sources.DocumentSource`
- `dataclasses.dataclass`
- `embedder_factory.EmbedderFactory`
- `logging`
- `os`
- `psycopg2`
- `qdrant_manager.QdrantManager`
- `semantic_chunker.SemanticChunker`
- `sys`
- `time`
- `typing.Any`

## Class: `AsyncEmbeddingPipeline`

Asyncio tabanli embedding pipeline.

Dokumanlari outbox'tan async stream ederek isler:
outbox -> chunking -> embedding -> Qdrant upsert

Her dokuman islendikten sonra ProgressReport yield eder;
bu sayede çagiran kod gerçek zamanli ilerlemeyi takip edebilir.

Kullanim:
    pipeline = AsyncEmbeddingPipeline()
    token = CancellationToken()

    async for progress in pipeline.process_stream(doc_type="kanun", token=token):
        print(f"{progress.processed}/{progress.total} - {progress.stage}")

**Methods:** 11

### `AsyncEmbeddingPipeline.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 211–230 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `cpu_count()`, `get_config()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._init_components()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 236–273 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `process_stream()` |

**Signature:**
```python
async def _init_components(self) -> None:
```

Pipeline bilesenlerini baslat.

Lazy loading: sadece ilk kullanimda yuklenir.

Side Effects:
    - self._embedder, self._chunker, self._qm baslatilir.
    - Qdrant baglantisi acilir.

Raises:
    RuntimeError: Bilesenler yuklenemezse.

**Calls:** `SemanticChunker()`, `QdrantManager()`, `error()`, `ConnectionError()`, `get_event_loop()`, `RuntimeError()`, `info()`, `run_in_executor()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._close_components()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 275–297 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `process_stream()` |

**Signature:**
```python
async def _close_components(self) -> None:
```

Pipeline bilesenlerini temizle.

Side Effects:
    - Tüm bilesenler kapatilir/bellekten kaldirilir.

**Calls:** `unload()`, `info()`, `disconnect()`, `warning()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._stream_docs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 303–356 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `process_stream()` |

**Signature:**
```python
async def _stream_docs(
```

Outbox'tan dokumanlari async stream et.

PostgreSQL'den dokumanlari ceker ve async generator
olarak yield eder. Bellek verimli: bir dokumani cekip
yield eder, sonrakini bekler.

Args:
    doc_type: Dokuman tipi filtresi.
    max_docs: Maksimum dokuman sayisi.

Yields:
    Dict[str, Any]: Dokuman verisi (id, doc_id, doc_type, text, title).

Raises:
    RuntimeError: DB baglanti hatasi.

**Calls:** `_stream_all_docs()`, `sleep()`, `stream_yargitay_kararlari()`, `stream_yonetmelikler()`, `error()`, `stream_kanunlar()`, `RuntimeError()`, `stream_danistay_kararlari()`, `DocumentSource()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._stream_all_docs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 358–380 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_stream_docs()` |

**Signature:**
```python
def _stream_all_docs(
```

Tum dokuman kaynaklarini ard arda stream et (P0-3).

doc_type None oldugunda kanunlar, yonetmelikler,
yargitay ve danistay kararlarini sirasiyla yield eder.

**Calls:** `stream_method()`, `warning()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._async_chunk()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 386–421 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_process_single_doc()`, `test_chunker_none_guard()` |

**Signature:**
```python
async def _async_chunk(
```

Dokumani async chunk'lara ayir.

Chunker senkron oldugundan run_in_executor ile
thread pool'da calistirilir.

Args:
    doc: Dokuman verisi.

Returns:
    List[Chunk]: Chunk listesi.

Raises:
    RuntimeError: _init_components() cagrilmadan once
        bu metod cagrilirsa.

Performance:
    ~50-500 ms (dokuman boyutuna bagli).

**Calls:** `RuntimeError()`, `run_in_executor()`, `get()`, `get_event_loop()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._async_embed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 423–457 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_process_single_doc()`, `test_embedder_none_guard()`, `test_async_embed_calls_encode_documents()` |

**Signature:**
```python
async def _async_embed(
```

Chunk'lari async embed et.

Batch halinde embedding uretir.

Args:
    chunks: Chunk listesi.

Returns:
    List[List[float]]: Vektor listesi.

Raises:
    RuntimeError: _init_components() cagrilmadan once
        bu metod cagrilirsa.

Performance:
    ~10-100 ms/chunk (GPU varsa), ~100-500 ms/chunk (CPU).

**Calls:** `RuntimeError()`, `run_in_executor()`, `get_event_loop()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._async_upsert()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 459–496 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_process_single_doc()`, `test_qm_none_guard()`, `test_upsert_records_to_qdrant()` |

**Signature:**
```python
async def _async_upsert(
```

Chunk'lari Qdrant'a async upsert et.

Args:
    chunks: Chunk listesi.
    vectors: Vektor listesi.
    doc: Dokuman verisi (metadata icin).

Returns:
    Dict[str, Any]: Qdrant upsert sonucu.

Raises:
    RuntimeError: Qdrant yazma hatasi veya
        _init_components() cagrilmadan erisim.

**Calls:** `RuntimeError()`, `run_in_executor()`, `error()`, `get_event_loop()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._process_single_doc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 502–541 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `process_stream()` |

**Signature:**
```python
async def _process_single_doc(
```

Tek dokumani isle: chunk -> embed -> upsert.

Paralel olarak chunking ve embedding yapilabilir
ama upsert oncesi embedding tamamlanmalidir.

Args:
    doc: Dokuman verisi.

Returns:
    Tuple[int, bool]: (chunk sayisi, basarili mi).

Pipeline:
    1. Chunking (thread pool)
    2. Embedding (thread pool)
    3. Upsert (thread pool)

**Calls:** `error()`, `_async_upsert()`, `_async_embed()`, `_async_chunk()`, `len()`, `debug()`, `warning()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline.process_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 547–708 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `_run_pipeline()` |

**Signature:**
```python
async def process_stream(
```

Dokumanlari async stream et ve isle.

Her dokuman islendikten sonra ProgressReport yield eder.
Bu sayede cagiran kod gercek zamanli ilerlemeyi takip edebilir.

Args:
    doc_type: Dokuman tipi filtresi (kanun/yonetmelik).
    max_docs: Maksimum islenecek dokuman sayisi.
    token: Iptal token'i (opsiyonel).

Yields:
    ProgressReport: Her dokumandan sonra ilerleme raporu.

Raises:
    asyncio.CancelledError: token.cancel() cagrildiysa.
    RuntimeError: Kritik hata durumunda.

Ornek:
    async

**Calls:** `process_with_semaphore()`, `_close_components()`, `get()`, `put()`, `error()`, `create_task()`, `producer()`, `Semaphore()`, `CancellationToken()`, `time()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `AsyncEmbeddingPipeline._count_docs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 714–754 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `process_stream()`, `test_count_docs_max_docs_param()` |

**Signature:**
```python
async def _count_docs(
```

Toplam dokuman sayisini async olarak al.

Args:
    doc_type: Dokuman tipi filtresi.
    max_docs: Maksimum dokuman sayisi limiti.

Returns:
    int: Toplam dokuman sayisi.

**Calls:** `execute()`, `fetchone()`, `cursor()`, `error()`, `connect()`, `get_event_loop()`, `run_in_executor()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


## Class: `CancellationToken`

Guvenli iptal mekanizmasi.

Async pipeline'in disaridan guvenli sekilde durdurulmasini saglar.

Kullanim:
    token = CancellationToken()
    # Durdurmak icin:
    token.cancel()
    # Kontrol etmek icin:
    if token.is_cancelled:
        break

Thread-Safety:
    asyncio.single-threaded icin tasarlanmistir.
    Multi-thread ortaminda Lock ile korunmalidir.

**Methods:** 5

### `CancellationToken.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 139–141 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `CancellationToken.cancel()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 143–151 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_cmd_stop()`, `_cleanup()`, `stop_cleanup_job()` |

**Signature:**
```python
def cancel(self, reason: str = "Kullanici tarafindan durduruldu") -> None:
```

Pipeline'i iptal et.

Args:
    reason: Iptal nedeni.

**Calls:** `info()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `CancellationToken.is_cancelled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 154–156 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def is_cancelled(self) -> bool:
```

Iptal edildi mi?

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `CancellationToken.reason()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 159–161 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def reason(self) -> str:
```

Iptal nedeni.

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


### `CancellationToken.check()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 163–170 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `process_stream()` |

**Signature:**
```python
def check(self) -> None:
```

Iptal edildiyse exception firlat.

Raises:
    asyncio.CancelledError: Pipeline iptal edildiyse.

**Calls:** `CancelledError()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`


## Class: `ProgressReport`

Pipeline ilerleme raporu.

Her async adimda yield edilen durum raporu.

Attributes:
    stage: Su anki asama (outbox/chunking/embedding/upserting/done/error).
    status: Genel durum (running/paused/completed/failed).
    total: Toplam dokuman sayisi.
    processed: Islenen dokuman sayisi.
    failed: Basarisiz dokuman sayisi.
    current_doc_id: Su an islenen dokuman ID.
    current_doc_title: Su an islenen dokuman basligi.
    elapsed_seconds: Gecen sure.
    docs_per_second: Islem hizi.
    c

**Methods:** 1

### `ProgressReport.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/async_pipeline.py` |
| **Line** | 99–114 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Calls:** `round()`

**Imports:** `asyncio`, `logging`, `os`, `sys`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `typing.Any`

