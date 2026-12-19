# dlq_v2.py
**Path:** `/home/gm/_rag_system_pro/dlq_v2.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 13

---

## Imports

- `config.get_config`
- `dataclasses.dataclass`
- `datetime.UTC`
- `datetime.datetime`
- `datetime.timedelta`
- `logging`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `typing.Any`

## Class: `DLQEntry`

DLQ kayit veri yapisi.

**Methods:** 0

## Class: `DLQManagerV2`

Dead Letter Queue v2 yoneticisi.

PostgreSQL dlq_v2 tablosu uzerinde calisir.
Exponential backoff, quarantine, otomatik retry mantigi.

Args:
    dsn: PostgreSQL DSN; None ise config'den.

Thread-Safety:
    Her metod bagimsiz transaction; thread-safe degil.
    Multi-thread senaryoda her thread kendi instance uretmeli.

Security:
    stack_trace PII icerebilir; loglama sirasinda maskeleme uygulanir.
    SQL injection onlemi: parameterized query.

**Methods:** 11

### `DLQManagerV2.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 87–98 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, dsn: str | None = None) -> None:
```

**Calls:** `getattr()`, `get_config()`, `hasattr()`, `info()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 100–108 |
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

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.record_failure()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 110–182 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `process_event()`, `generate_stream()`, `test_record_failure()`, `test_dlq_integration()`, `call()` |

**Signature:**
```python
def record_failure(
```

Basarisiz dokumani DLQ'ya kaydet.

Args:
    doc_id: Dokuman ID.
    doc_type: Dokuman tipi.
    source_table: Kaynak tablo adi.
    error_message: Hata mesaji (kisa).
    stack_trace: Tam stack trace (uzun).
    doc_hash: Dokuman hash (opsiyonel).

Returns:
    int: DLQ kayit ID.

Side Effects:
    dlq_v2 tablosuna INSERT (conflict durumunda UPDATE).
    next_retry_at hesaplanir (exponential backoff).

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `error()`, `_compute_next_retry()`, `isoformat()`, `_connect()`, `commit()`, `warning()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2._compute_next_retry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 184–198 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `record_failure()`, `mark_retrying()`, `test_exponential_backoff()`, `test_quarantine_boundary()` |

**Signature:**
```python
def _compute_next_retry(self, retry_count: int) -> datetime | None:
```

Exponential backoff ile sonraki retry zamanini hesapla.

Args:
    retry_count: Mevcut retry sayisi (0-based).

Returns:
    datetime veya None (max retries asildiysa).

**Calls:** `now()`, `len()`, `timedelta()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.get_retryable()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 200–250 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_get_retryable()`, `test_dlq_integration()`, `dlq_retry_task()` |

**Signature:**
```python
def get_retryable(
```

Retry edilebilecek DLQ kayitlarini getir.

Kosullar:
    - status = 'failed'
    - next_retry_at <= NOW()
    - retry_count < max_retries

Args:
    doc_type: Filtre.
    limit: Maksimum kayit.

Returns:
    List[DLQEntry]: Retry edilecek kayitlar.

**Calls:** `execute()`, `close()`, `_row_to_entry()`, `fetchall()`, `cursor()`, `_connect()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.get_quarantined()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 252–292 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_get_quarantined()` |

**Signature:**
```python
def get_quarantined(
```

Quarantine'daki kayitlari getir.

Args:
    doc_type: Filtre.
    limit: Maksimum kayit.

Returns:
    List[DLQEntry]: Quarantine kayitlari.

**Calls:** `execute()`, `close()`, `_row_to_entry()`, `fetchall()`, `cursor()`, `_connect()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.mark_resolved()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 294–322 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_mark_resolved()`, `test_dlq_integration()`, `dlq_retry_task()` |

**Signature:**
```python
def mark_resolved(
```

DLQ kaydini cozulmus olarak isaretle.

Args:
    dlq_id: DLQ kayit ID.
    resolution_notes: Cozum notu.

Side Effects:
    status='resolved', resolved_at=NOW().

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `info()`, `commit()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.mark_retrying()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 324–353 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `dlq_retry_task()` |

**Signature:**
```python
def mark_retrying(self, dlq_id: int) -> None:
```

DLQ kaydini retry asamasinda olarak isaretle.

Args:
    dlq_id: DLQ kayit ID.

Side Effects:
    status='retrying', next_retry_at guncellenir.

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `_compute_next_retry()`, `_connect()`, `commit()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2._row_to_entry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 355–372 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_retryable()`, `get_quarantined()` |

**Signature:**
```python
def _row_to_entry(self, row: dict[str, Any]) -> DLQEntry:
```

PostgreSQL row -> DLQEntry.

**Calls:** `isoformat()`, `DLQEntry()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 374–395 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

DLQ istatistiklerini dondur.

Returns:
    Dict: failed, retrying, quarantined, resolved sayilari.

**Calls:** `execute()`, `close()`, `get()`, `cursor()`, `fetchall()`, `sum()`, `values()`, `_connect()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`


### `DLQManagerV2.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/dlq_v2.py` |
| **Line** | 397–424 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

DLQ saglik kontrolu.

Returns:
    Dict: status, component, stats, message.

**Calls:** `str()`, `type()`, `join()`, `append()`, `get_stats()`

**Imports:** `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`, `psycopg2`, `config.get_config`

