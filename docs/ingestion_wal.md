# ingestion_wal.py
**Path:** `/home/gm/_rag_system_pro/ingestion_wal.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 14

---

## Imports

- `config.get_config`
- `dataclasses.dataclass`
- `hashlib`
- `logging`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `typing.Any`

## Class: `IngestionWAL`

Idempotent ingestion + WAL manifest yoneticisi.

PostgreSQL ingestion_state tablosu uzerinde calisir.
Her islem adimi (pending -> chunking -> embedding -> upserting -> done)
atomik olarak kaydedilir.

Args:
    dsn: PostgreSQL DSN; None ise config'den alinir.
    checkpoint_interval: Checkpoint araligi; None ise config'den.

Thread-Safety:
    Her metod bagimsiz transaction acar; thread-safe degil.
    Multi-thread senaryoda her thread kendi instance uretmeli.

Security:
    doc_hash PII icermez

**Methods:** 12

### `IngestionWAL.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 99–114 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `info()`, `get_config()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 116–124 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `publish_event()`, `poll_pending_events()`, `mark_published()`, `mark_failed()` |

**Signature:**
```python
def _connect(self):
```

PostgreSQL baglantisi olustur.

Returns:
    psycopg2 connection.
    
Caller's responsibility: Baglantiyi kapatmak (conn.close() veya context manager).

**Calls:** `connect()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.compute_doc_hash()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 127–130 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_compute_doc_hash_deterministic()` |

**Signature:**
```python
def compute_doc_hash(doc_id: str, doc_type: str, text: str) -> str:
```

Belgenin ilk 5000 karakterini ve id/tipini kullanarak SHA-256 hash hesaplar.

**Calls:** `encode()`, `sha256()`, `hexdigest()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.is_already_processed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 132–167 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_idempotency_skip()`, `test_idempotency_reprocess()` |

**Signature:**
```python
def is_already_processed(
```

Dokuman daha once basariyla islenmis mi?

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    doc_hash: Mevcut hash.

Returns:
    bool: True ise status='done' VE hash eslesiyorsa.
          False ise yeniden islenmeli (hash degismis veya hic islenmemis).

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `_connect()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.begin()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 169–211 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `process_event()`, `test_wal_lifecycle()`, `test_checkpoint_flush()` |

**Signature:**
```python
def begin(
```

WAL kaydini baslat (status='pending').

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    source_table: Kaynak PostgreSQL tablo adi.
    doc_hash: Dokuman hash'i.

Side Effects:
    ingestion_state tablosuna INSERT (conflict durumunda UPDATE).

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `_maybe_checkpoint()`, `commit()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.update_status()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 213–260 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `process_event()`, `test_wal_lifecycle()`, `test_checkpoint_flush()` |

**Signature:**
```python
def update_status(
```

WAL durumunu guncelle.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    status: Yeni durum ('chunking', 'embedding', 'upserting', 'done').
    chunk_count: Chunk sayisi (chunking asamasinda).
    vector_checksum: Vektor checksum (upserting/done asamasinda).

Side Effects:
    ingestion_state tablosu UPDATE.

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `_maybe_checkpoint()`, `commit()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.complete()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 262–297 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `process_event()`, `test_wal_lifecycle()` |

**Signature:**
```python
def complete(
```

Islemi basariyla tamamla (status='done').

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    vector_checksum: Vektor checksum.

Side Effects:
    status='done', indexed_at=NOW(), retry_count=0.

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `_maybe_checkpoint()`, `debug()`, `commit()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.fail()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 299–331 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_admin_state_class()`, `test_ollama_provider()`, `test_openai_provider()`, `test_anthropic_provider()`, `test_streaming_method()`, `test_generate_rag_method()`, `test_rag_chain_class()`, `test_run_method()` |

**Signature:**
```python
def fail(
```

Islemi basarisiz olarak isaretle.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    error_message: Hata mesaji.

Side Effects:
    status='failed', last_error kaydedilir.

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `commit()`, `warning()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL._maybe_checkpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 333–348 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `begin()`, `update_status()`, `complete()` |

**Signature:**
```python
def _maybe_checkpoint(self) -> None:
```

Checkpoint interval'e gore flush yap.

Side Effects:
    PostgreSQL WAL flush (fsync).

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `info()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.get_pending()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 350–406 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run()`, `test_wal_integration_simulated()` |

**Signature:**
```python
def get_pending(
```

Islenmemis/basarisiz dokumanlari getir (resume icin).

Args:
    doc_type: Dokuman tipi filtresi.
    limit: Maksimum kayit sayisi.

Returns:
    List[WALEntry]: status != 'done' olan kayitlar.

**Calls:** `execute()`, `close()`, `fetchall()`, `cursor()`, `WALEntry()`, `_connect()`, `isoformat()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 408–436 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

WAL istatistiklerini dondur.

Returns:
    Dict: toplam, done, pending, failed, chunking, embedding, upserting sayilari.

**Calls:** `execute()`, `fetchone()`, `close()`, `get()`, `cursor()`, `fetchall()`, `_connect()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


### `IngestionWAL.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/ingestion_wal.py` |
| **Line** | 438–465 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

WAL saglik kontrolu.

Returns:
    Dict: status, component, message, stats.

**Calls:** `str()`, `type()`, `join()`, `append()`, `get_stats()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`, `psycopg2.extras.RealDictCursor`


## Class: `WALEntry`

Tek bir WAL kaydinin veri yapisi.

**Methods:** 0
