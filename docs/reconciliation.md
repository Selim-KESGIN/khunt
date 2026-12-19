# reconciliation.py
**Path:** `/home/gm/_rag_system_pro/reconciliation.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 13

---

## Imports

- `config.get_config`
- `dataclasses.dataclass`
- `datetime.UTC`
- `datetime.datetime`
- `hashlib`
- `ingestion_wal.IngestionWAL`
- `json`
- `logging`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `psycopg2.sql`
- `qdrant_manager.QdrantManager`
- `typing.Any`

## Class: `DriftItem`

Tek bir uyumsuzluk kaydi.

**Methods:** 0

## Class: `ReconciliationWorker`

PostgreSQL <-> Qdrant drift detection ve onarim.

Args:
    dsn: PostgreSQL DSN.
    qm: QdrantManager instance; None ise yeni olusturur.
    auto_fix: True ise drift tespit edilenleri otomatik isle.
    dry_run: True ise sadece rapor, write yapmaz.

Thread-Safety:
    Tek thread kullanimi icin tasarlanmistir.

Security:
    Read-only sorgular PII icermez; write islemleri doc_id bazli.

**Methods:** 11

### `ReconciliationWorker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 79–94 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `get_config()`, `IngestionWAL()`, `info()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._get_qm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 96–102 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `check_drift()`, `create_shadow_collection()`, `run()`, `_fetch_qdrant_docs()`, `process_event()` |

**Signature:**
```python
def _get_qm(self) -> QdrantManager:
```

Lazy QdrantManager baslatma.

**Calls:** `connect()`, `ConnectionError()`, `QdrantManager()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._connect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 104–112 |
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

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker.run()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 114–234 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |
| **Called by** | `handle_ingest()`, `main()`, `run_shadow_index()`, `_encode_single()`, `run()`, `setup_schema()`, `execute_write()`, `execute_read()` |

**Signature:**
```python
def run(
```

Reconciliation calistir.

Args:
    tenant_id: Tenant filtresi (kanun/yonetmelik/yargitay/danistay).
    doc_type: Dokuman tipi filtresi.

Returns:
    Dict: Drift raporu.
        - tenant_id, run_at
        - pg_count, qdrant_count
        - missing_in_qdrant, missing_in_pg, checksum_mismatch
        - drift_items listesi
        - auto_fix uygulananlar (eger auto_fix=True)

Side Effects:
    reconciliation_state tablosuna rapor INSERT.
    auto_fix=True ise Qdrant upsert/delete yapilir.

**Calls:** `_trigger_reindex()`, `get()`, `next()`, `_fetch_pg_docs()`, `delete_by_doc_id()`, `isoformat()`, `append()`, `now()`, `len()`, `DriftItem()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._fetch_pg_docs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 236–276 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `run()`, `health()` |

**Signature:**
```python
def _fetch_pg_docs(
```

PostgreSQL ingestion_state'ten islenmis dokumanlari cek.

**Calls:** `execute()`, `close()`, `join()`, `cursor()`, `fetchall()`, `SQL()`, `tuple()`, `_connect()`, `format()`, `append()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._fetch_qdrant_docs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 278–305 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `run()`, `health()` |

**Signature:**
```python
def _fetch_qdrant_docs(
```

Qdrant'tan doc_id bazli payload'lari cek.

**Calls:** `get()`, `values()`, `list()`, `scroll_all()`, `_get_qm()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._compute_payload_hash()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 308–312 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def _compute_payload_hash(payload: dict[str, Any]) -> str:
```

Payload'tan deterministik hash uret (checksum karsilastirmasi icin).

**Calls:** `dumps()`, `encode()`, `sha256()`, `hexdigest()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._trigger_reindex()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 314–330 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()` |

**Signature:**
```python
def _trigger_reindex(self, doc_id: str, doc_type: str) -> None:
```

Dokumani yeniden islemek icin WAL status='pending' yap.

**Calls:** `execute()`, `close()`, `cursor()`, `_connect()`, `info()`, `commit()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._save_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 332–360 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()` |

**Signature:**
```python
def _save_report(self, report: dict[str, Any]) -> None:
```

Raporu reconciliation_state tablosuna kaydet.

**Calls:** `execute()`, `close()`, `get()`, `cursor()`, `_connect()`, `len()`, `dumps()`, `commit()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker._drift_to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 362–371 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()` |

**Signature:**
```python
def _drift_to_dict(self, item: DriftItem) -> dict[str, Any]:
```

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`


### `ReconciliationWorker.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/reconciliation.py` |
| **Line** | 373–390 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Saglik kontrolu.

**Calls:** `str()`, `type()`, `_fetch_pg_docs()`, `len()`, `_fetch_qdrant_docs()`

**Imports:** `hashlib`, `logging`, `dataclasses.dataclass`, `datetime.UTC`, `datetime.datetime`, `typing.Any`, `psycopg2`, `psycopg2.sql`

