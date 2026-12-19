# test_feedback_aggregation.py
**Path:** `/home/gm/_rag_system_pro/tests/test_feedback_aggregation.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `feedback.storage.FeedbackStorage`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_db()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_aggregation.py` |
| **Line** | 8–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.storage.FeedbackStorage`


### `test_save_feedback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_aggregation.py` |
| **Line** | 16–31 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_save_feedback(mock_db):
```

**Calls:** `save_feedback()`, `FeedbackStorage()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.storage.FeedbackStorage`


### `test_aggregation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_aggregation.py` |
| **Line** | 33–43 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_aggregation(mock_db):
```

**Calls:** `FeedbackStorage()`, `get_aggregated_metrics()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.storage.FeedbackStorage`

