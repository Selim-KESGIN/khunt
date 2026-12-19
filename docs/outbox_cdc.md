# outbox_cdc.py
**Path:** `/home/gm/_rag_system_pro/outbox_cdc.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 14

---

## Imports

- `collections.abc.Callable`
- `config.get_config`
- `dataclasses.dataclass`
- `datetime.UTC`
- `datetime.datetime`
- `json`
- `logging`
- `pika`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `psycopg2.sql`
- `redis`
- `select`
- `typing.Any`

## Class: `OutboxCDC`

Outbox Pattern + CDC yonetici.

PostgreSQL outbox_events tablosu uzerinde calisir.
Event uretme (producer) ve tuketme (consumer) fonksiyonlari.

Args:
    dsn: PostgreSQL DSN; None ise config'den alinir.
    broker_type: "redis", "rabbitmq", "pg_notify", "polling".

Thread-Safety:
    Producer tarafi thread-safe (ayri transaction).
    Consumer tarafi tek thread'te calismali.

Security:
    Event payload'ta PII olmamali; sadece doc_id, doc_type, title.
    SQL injection onlemi: parameterized que

**Methods:** 12

### `OutboxCDC.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 109–126 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `_init_broker()`, `get_config()`, `info()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC._init_broker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 128–153 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `__init__()` |

**Signature:**
```python
def _init_broker(self) -> None:
```

Broker baglantisini baslat.

**Calls:** `queue_declare()`, `close()`, `BlockingConnection()`, `from_url()`, `ping()`, `channel()`, `URLParameters()`, `info()`, `warning()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 155–163 |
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

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.publish_event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 165–226 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `publish_document_event()`, `test_publish_event()`, `test_publish_same_transaction()` |

**Signature:**
```python
def publish_event(
```

Outbox'a event yaz.

DIKKAT: BU METOD, ILGILI AGGREGATE ISLEMI ILE (ORNEGIN DOKUMAN KAYDI)
AYNI TRANSACTION ICINDE CAGIRILMALIDIR. Boylece eventual consistency
garanti altina alinir.

Args:
    aggregate_type: 'document', 'chunk', 'vector'.
    aggregate_id: doc_id veya chunk_id.
    event_type: 'created', 'updated', 'deleted', 'embedded', 'indexed'.
    payload: JSON-serializable dict; PII icermemeli.
    conn: Mevcut PostgreSQL baglantisi (transaction paylasimi icin).
          None ise yeni b

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `_connect()`, `debug()`, `dumps()`, `commit()`, `rollback()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.poll_pending_events()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 228–271 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `start()`, `test_poll_pending()` |

**Signature:**
```python
def poll_pending_events(
```

Bekleyen event'leri poll et.

Args:
    limit: Maksimum event sayisi; None ise config'den.

Returns:
    List[OutboxEvent]: status='pending' olan event'ler.

**Calls:** `execute()`, `close()`, `fetchall()`, `cursor()`, `isoformat()`, `_connect()`, `OutboxEvent()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.mark_published()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 273–295 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `process_event()`, `test_mark_published()` |

**Signature:**
```python
def mark_published(self, event_id: int) -> None:
```

Event'i islenmis olarak isaretle.

Args:
    event_id: Outbox event ID.

Side Effects:
    status='published', published_at=NOW().

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `commit()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.mark_failed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 297–320 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_process_doc_with_fetch()`, `_process_batch()`, `test_mark_failed()` |

**Signature:**
```python
def mark_failed(self, event_id: int, error_message: str) -> None:
```

Event'i basarisiz olarak isaretle.

Args:
    event_id: Outbox event ID.
    error_message: Hata mesaji.

Side Effects:
    status='failed', error_message kaydedilir.

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `commit()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.listen_pg_notify()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 322–369 |
| **Type** | method |
| **Complexity** | 6  |

**Signature:**
```python
def listen_pg_notify(
```

PostgreSQL NOTIFY/LISTEN ile real-time event dinleme.

Args:
    callback: Event geldiginde cagrılacak fonksiyon.

Raises:
    RuntimeError: Baglanti koparsa.

Side Effects:
    Bloklayici dinleme; ayri thread'te calistirilmali.

**Calls:** `loads()`, `close()`, `get()`, `Identifier()`, `set_isolation_level()`, `callback()`, `OutboxEvent()`, `select()`, `error()`, `pop()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.push_to_redis_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 371–396 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def push_to_redis_stream(self, event: OutboxEvent) -> None:
```

Event'i Redis Stream'e push et.

Args:
    event: OutboxEvent.

Side Effects:
    Redis XADD.

**Calls:** `error()`, `debug()`, `xadd()`, `dumps()`, `warning()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.read_from_redis_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 398–447 |
| **Type** | method |
| **Complexity** | 6  |

**Signature:**
```python
def read_from_redis_stream(
```

Redis Stream'den event oku (consumer group).

Args:
    consumer_name: Consumer adi.
    count: Max okunacak event.
    block_ms: Bloklama suresi ms.

Returns:
    List[Dict]: Event listesi.

**Calls:** `loads()`, `get()`, `error()`, `int()`, `xreadgroup()`, `xgroup_create()`, `decode()`, `append()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.ack_redis_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 449–460 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def ack_redis_stream(self, message_id: bytes) -> None:
```

Redis Stream mesajini acknowledge et.

Args:
    message_id: Redis message ID.

**Calls:** `error()`, `xack()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


### `OutboxCDC.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/outbox_cdc.py` |
| **Line** | 462–487 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

OutboxCDC saglik kontrolu.

Returns:
    Dict: status, broker, pending_count, message.

**Calls:** `execute()`, `fetchone()`, `close()`, `type()`, `str()`, `cursor()`, `_connect()`

**Imports:** `json`, `logging`, `select`, `collections.abc.Callable`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`


## Class: `OutboxEvent`

Outbox event veri yapisi.

**Methods:** 0
