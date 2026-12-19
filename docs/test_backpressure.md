# test_backpressure.py
**Path:** `/home/gm/_rag_system_pro/tests/test_backpressure.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `backpressure.BackpressureManager`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_allow_ingest()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_backpressure.py` |
| **Line** | 7–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_allow_ingest(mock_connect):
```

**Calls:** `MagicMock()`, `allow_ingest()`, `BackpressureManager()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `backpressure.BackpressureManager`


### `test_allow_ingest_paused()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_backpressure.py` |
| **Line** | 26–40 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_allow_ingest_paused(mock_connect):
```

**Calls:** `MagicMock()`, `allow_ingest()`, `BackpressureManager()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `backpressure.BackpressureManager`


### `test_consume_tokens_pg()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_backpressure.py` |
| **Line** | 43–65 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_consume_tokens_pg(mock_connect):
```

**Calls:** `MagicMock()`, `consume_tokens()`, `BackpressureManager()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `backpressure.BackpressureManager`


### `test_consume_tokens_pg_insufficient()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_backpressure.py` |
| **Line** | 68–84 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_consume_tokens_pg_insufficient(mock_connect):
```

**Calls:** `MagicMock()`, `consume_tokens()`, `BackpressureManager()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `backpressure.BackpressureManager`

