# event_driven.py
**Path:** `/home/gm/_rag_system_pro/event_driven.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 14

---

## Imports

- `config.get_config`
- `dataclasses.dataclass`
- `dlq_v2.DLQManagerV2`
- `embedder_factory.EmbedderFactory`
- `hashlib`
- `ingestion_wal.IngestionWAL`
- `logging`
- `numpy`
- `outbox_cdc.OutboxCDC`
- `outbox_cdc.OutboxEvent`
- `psycopg2`
- `psycopg2.sql`
- `qdrant_manager.QdrantManager`
- `semantic_chunker.SemanticChunker`
- `signal`
- `threading`
- `time`
- `traceback`
- `typing.Any`

## Class: `EventDrivenPipeline`

Event-Driven ingestion pipeline koordinatoru.

Producer tarafi: dokuman event'leri uretir (Redis Stream / RabbitMQ / Outbox).
Consumer tarafi: event'leri isler (LocalEventWorker veya Celery).

Args:
    broker_type: "redis", "rabbitmq", "pg_notify", "local".
    chunker: SemanticChunker instance; None ise yeni olusturur.
    embedder: EmbedderInterface instance; None ise factory'den.
    qm: QdrantManager instance; None ise yeni olusturur.

Thread-Safety:
    Producer metodlari thread-safe (ayri

**Methods:** 7

### `EventDrivenPipeline.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 94–111 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `SemanticChunker()`, `IngestionWAL()`, `get_config()`, `OutboxCDC()`, `info()`, `DLQManagerV2()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `EventDrivenPipeline._get_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 113–117 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `search()` |

**Signature:**
```python
def _get_embedder(self):
```

Lazy embedder baslatma.

**Calls:** `create()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `EventDrivenPipeline._get_qm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 119–125 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `check_drift()`, `create_shadow_collection()`, `run()`, `_fetch_qdrant_docs()`, `process_event()` |

**Signature:**
```python
def _get_qm(self):
```

Lazy QdrantManager baslatma.

**Calls:** `connect()`, `ConnectionError()`, `QdrantManager()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `EventDrivenPipeline.publish_document_event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 127–165 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_end_to_end_ingestion()`, `ingest_document_task()` |

**Signature:**
```python
def publish_document_event(
```

Dokuman event'i uret ve kuyruga gonder.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    title: Dokuman basligi.
    source_table: Kaynak PostgreSQL tablo adi.
    doc_text: Tam metin (opsiyonel; tavsiye edilmez, worker PostgreSQL'den ceker).

Returns:
    int: Event ID (outbox_events.id).

Side Effects:
    Outbox tablosuna event insert edilir.
    Redis Stream'e push edilir (broker=redis ise).

**Calls:** `info()`, `publish_event()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `EventDrivenPipeline.process_event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 167–270 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `start()`, `test_end_to_end_ingestion()`, `test_process_event_success()`, `ingest_document_task()` |

**Signature:**
```python
def process_event(self, event: OutboxEvent) -> IngestionResult:
```

Tek event'i isle: chunk -> embed -> upsert.

Pipeline:
    1. PostgreSQL'den doc_id ile metni cek.
    2. Idempotency kontrolu (hash eslesiyorsa atla).
    3. WAL baslat (status='pending').
    4. Chunking.
    5. Embedding.
    6. Qdrant upsert.
    7. WAL complete.
    8. Event mark published.

Args:
    event: OutboxEvent (doc_id, doc_type, payload).

Returns:
    IngestionResult: Sonuc.

Raises:
    RuntimeError: Kritik hata (DB baglanti, Qdrant, embedding).

Side Effects:
    PostgreSQL ing

**Calls:** `get()`, `encode_documents()`, `hexdigest()`, `mark_published()`, `array()`, `record_failure()`, `IngestionResult()`, `begin()`, `str()`, `ValueError()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `EventDrivenPipeline._fetch_document_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 272–323 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `process_event()`, `test_fetch_document_text()` |

**Signature:**
```python
def _fetch_document_text(
```

PostgreSQL'den dokuman metnini cek.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    source_table: Kaynak tablo adi.

Returns:
    str: Dokuman metni.

Raises:
    RuntimeError: Dokuman bulunamazsa.

**Calls:** `fetchone()`, `execute()`, `close()`, `cursor()`, `Identifier()`, `int()`, `get_config()`, `SQL()`, `connect()`, `split()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `EventDrivenPipeline.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 325–338 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Pipeline saglik kontrolu.

Returns:
    Dict: status, broker, wal, dlq, cdc durumlari.

**Calls:** `health()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


## Class: `IngestionResult`

Tek bir ingestion isleminin sonucu.

**Methods:** 0

## Class: `LocalEventWorker`

Local (tek process) event worker.

Redis Stream / Outbox polling ile event'leri isler.
Gelistirme veya dusuk hacimli uretim icin.
Celery/RQ icin workers/celery_app.py kullanin.

Args:
    pipeline: EventDrivenPipeline instance.
    poll_interval: Polling araligi saniye (varsayilan: 5.0).
    max_events_per_poll: Her poll'de max event (varsayilan: 10).

Usage:
    worker = LocalEventWorker(pipeline)
    worker.start()  # Bloklayici

**Methods:** 4

### `LocalEventWorker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 358–371 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `signal()`, `Event()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `LocalEventWorker._signal_handler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 373–376 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def _signal_handler(self, signum, frame):
```

Graceful shutdown signal handler.

**Calls:** `info()`, `set()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `LocalEventWorker.start()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 378–405 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `parse_and_import_maddeler()`, `test_local_worker_stop()`, `_extract_signatures()`, `_mask_person()`, `detect_sections()` |

**Signature:**
```python
def start(self) -> None:
```

Worker'i baslat; bloklayici.

Side Effects:
    Sonsuz dongude event poll eder ve isler.
    Ctrl+C / SIGTERM ile durdurulur.

**Calls:** `is_set()`, `error()`, `poll_pending_events()`, `sleep()`, `info()`, `process_event()`, `warning()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`


### `LocalEventWorker.stop()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/event_driven.py` |
| **Line** | 407–413 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_local_worker_stop()` |

**Signature:**
```python
def stop(self) -> None:
```

Worker'i durdur.

Side Effects:
    _shutdown_event set edilir.

**Calls:** `set()`

**Imports:** `hashlib`, `logging`, `signal`, `threading`, `time`, `traceback`, `dataclasses.dataclass`, `typing.Any`

