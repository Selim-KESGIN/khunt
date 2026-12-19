# test_reformulation_logger.py
**Path:** `/home/gm/_rag_system_pro/tests/test_reformulation_logger.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `feedback.reformulation_logger.ReformulationLogger`
- `time`

## Functions

### `test_no_reformulation_on_first_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reformulation_logger.py` |
| **Line** | 6–9 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_no_reformulation_on_first_query():
```

**Calls:** `ReformulationLogger()`, `log_query()`

**Imports:** `time`, `feedback.reformulation_logger.ReformulationLogger`


### `test_reformulation_logged()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reformulation_logger.py` |
| **Line** | 11–24 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_reformulation_logged():
```

**Calls:** `ReformulationLogger()`, `log_query()`

**Imports:** `time`, `feedback.reformulation_logger.ReformulationLogger`


### `test_timeout_no_reformulation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_reformulation_logger.py` |
| **Line** | 26–34 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_timeout_no_reformulation():
```

**Calls:** `sleep()`, `ReformulationLogger()`, `log_query()`

**Imports:** `time`, `feedback.reformulation_logger.ReformulationLogger`

