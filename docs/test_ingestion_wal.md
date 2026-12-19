# test_ingestion_wal.py
**Path:** `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py`
**Functions:** 6 | **Classes:** 0
**Chunks:** 6

---

## Imports

- `ingestion_wal.IngestionWAL`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_compute_doc_hash_deterministic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py` |
| **Line** | 6–21 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_compute_doc_hash_deterministic():
```

**Calls:** `compute_doc_hash()`, `IngestionWAL()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `ingestion_wal.IngestionWAL`


### `test_idempotency_skip()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py` |
| **Line** | 25–37 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_idempotency_skip(mock_connect):
```

**Calls:** `is_already_processed()`, `MagicMock()`, `IngestionWAL()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `ingestion_wal.IngestionWAL`


### `test_idempotency_reprocess()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py` |
| **Line** | 41–53 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_idempotency_reprocess(mock_connect):
```

**Calls:** `is_already_processed()`, `MagicMock()`, `IngestionWAL()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `ingestion_wal.IngestionWAL`


### `test_wal_lifecycle()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py` |
| **Line** | 57–80 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_wal_lifecycle(mock_connect):
```

**Calls:** `begin()`, `IngestionWAL()`, `assert_called()`, `MagicMock()`, `complete()`, `update_status()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `ingestion_wal.IngestionWAL`


### `test_wal_fail()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py` |
| **Line** | 84–99 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_wal_fail(mock_connect):
```

**Calls:** `MagicMock()`, `fail()`, `IngestionWAL()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `ingestion_wal.IngestionWAL`


### `test_checkpoint_flush()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_ingestion_wal.py` |
| **Line** | 103–118 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_checkpoint_flush(mock_connect):
```

**Calls:** `begin()`, `IngestionWAL()`, `MagicMock()`, `isinstance()`, `update_status()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `ingestion_wal.IngestionWAL`

