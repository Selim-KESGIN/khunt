# test_outbox_cdc.py
**Path:** `/home/gm/_rag_system_pro/tests/test_outbox_cdc.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `datetime.UTC`
- `datetime.datetime`
- `outbox_cdc.OutboxCDC`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `test_publish_event()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_outbox_cdc.py` |
| **Line** | 8–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_publish_event(mock_connect):
```

**Calls:** `MagicMock()`, `assert_called_once()`, `OutboxCDC()`, `publish_event()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `outbox_cdc.OutboxCDC`


### `test_publish_same_transaction()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_outbox_cdc.py` |
| **Line** | 30–51 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_publish_same_transaction(mock_connect):
```

**Calls:** `OutboxCDC()`, `MagicMock()`, `publish_event()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `outbox_cdc.OutboxCDC`


### `test_poll_pending()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_outbox_cdc.py` |
| **Line** | 54–82 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_poll_pending(mock_connect):
```

**Calls:** `MagicMock()`, `OutboxCDC()`, `len()`, `now()`, `poll_pending_events()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `outbox_cdc.OutboxCDC`


### `test_mark_published()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_outbox_cdc.py` |
| **Line** | 85–97 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_mark_published(mock_connect):
```

**Calls:** `mark_published()`, `OutboxCDC()`, `MagicMock()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `outbox_cdc.OutboxCDC`


### `test_mark_failed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_outbox_cdc.py` |
| **Line** | 100–112 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_mark_failed(mock_connect):
```

**Calls:** `OutboxCDC()`, `MagicMock()`, `mark_failed()`, `patch()`

**Imports:** `datetime.UTC`, `datetime.datetime`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `outbox_cdc.OutboxCDC`

