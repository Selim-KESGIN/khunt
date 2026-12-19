# collector.py
**Path:** `/home/gm/_rag_system_pro/feedback/collector.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `feedback.storage.FeedbackStorage`
- `feedback.validator.FeedbackValidator`
- `typing.Any`

## Class: `FeedbackCollector`

**Methods:** 2

### `FeedbackCollector.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/collector.py` |
| **Line** | 13–15 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `FeedbackValidator()`, `FeedbackStorage()`

**Imports:** `typing.Any`, `feedback.storage.FeedbackStorage`, `feedback.validator.FeedbackValidator`


### `FeedbackCollector.receive_feedback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/collector.py` |
| **Line** | 17–37 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_feedback_api_valid()`, `test_feedback_api_invalid()` |

**Signature:**
```python
def receive_feedback(self, data: dict[str, Any], ip_address: str = "") -> tuple[bool, str]:
```

Gelen form verisini isler.

Returns:
    Tuple[bool, str]: (Success, Message)

**Calls:** `save_feedback()`, `validate_and_sanitize()`, `get()`

**Imports:** `typing.Any`, `feedback.storage.FeedbackStorage`, `feedback.validator.FeedbackValidator`

