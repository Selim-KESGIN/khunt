# test_feedback_validator.py
**Path:** `/home/gm/_rag_system_pro/tests/test_feedback_validator.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `feedback.validator.FeedbackValidator`

## Functions

### `test_query_length()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_validator.py` |
| **Line** | 4–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_query_length():
```

**Calls:** `FeedbackValidator()`, `validate_and_sanitize()`

**Imports:** `feedback.validator.FeedbackValidator`


### `test_pii_masking()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_validator.py` |
| **Line** | 14–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_pii_masking():
```

**Calls:** `FeedbackValidator()`, `validate_and_sanitize()`

**Imports:** `feedback.validator.FeedbackValidator`


### `test_spam_filter()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_validator.py` |
| **Line** | 29–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_spam_filter():
```

**Calls:** `FeedbackValidator()`, `validate_and_sanitize()`, `get()`

**Imports:** `feedback.validator.FeedbackValidator`


### `test_hash_spam()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_feedback_validator.py` |
| **Line** | 41–50 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_hash_spam():
```

**Calls:** `FeedbackValidator()`, `validate_and_sanitize()`, `get()`

**Imports:** `feedback.validator.FeedbackValidator`

