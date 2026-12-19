# test_dlq_v2.py
**Path:** `/home/gm/_rag_system_pro/tests/test_dlq_v2.py`
**Functions:** 6 | **Classes:** 0
**Chunks:** 6

---

## Imports

- `datetime.UTC`
- `datetime.datetime`
- `dlq_v2.DLQManagerV2`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_record_failure()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2.py` |
| **Line** | 8–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_record_failure(mock_connect):
```

**Calls:** `MagicMock()`, `assert_called_once()`, `DLQManagerV2()`, `patch()`, `record_failure()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`


### `test_exponential_backoff()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2.py` |
| **Line** | 26–38 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_exponential_backoff(mock_connect):
```

**Calls:** `total_seconds()`, `_compute_next_retry()`, `now()`, `DLQManagerV2()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`


### `test_quarantine_boundary()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2.py` |
| **Line** | 41–44 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_quarantine_boundary(mock_connect):
```

**Calls:** `_compute_next_retry()`, `DLQManagerV2()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`


### `test_mark_resolved()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2.py` |
| **Line** | 47–58 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_mark_resolved(mock_connect):
```

**Calls:** `MagicMock()`, `DLQManagerV2()`, `mark_resolved()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`


### `test_get_retryable()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2.py` |
| **Line** | 61–92 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_retryable(mock_connect):
```

**Calls:** `MagicMock()`, `get_retryable()`, `now()`, `len()`, `DLQManagerV2()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`


### `test_get_quarantined()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_dlq_v2.py` |
| **Line** | 95–125 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_quarantined(mock_connect):
```

**Calls:** `MagicMock()`, `get_quarantined()`, `now()`, `len()`, `DLQManagerV2()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `dlq_v2.DLQManagerV2`

