# test_write_scoring.py
**Path:** `/home/gm/_rag_system_pro/tests/test_write_scoring.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `memory.write_policy.MemoryWriteScorer`
- `pytest`

## Functions

### `test_importance_calculation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_write_scoring.py` |
| **Line** | 5–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_importance_calculation():
```

**Calls:** `approx()`, `MemoryWriteScorer()`, `_calculate_importance()`

**Imports:** `pytest`, `memory.write_policy.MemoryWriteScorer`


### `test_recurrence_boost()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_write_scoring.py` |
| **Line** | 16–25 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_recurrence_boost():
```

**Calls:** `MemoryWriteScorer()`, `calculate_write_score()`

**Imports:** `pytest`, `memory.write_policy.MemoryWriteScorer`


### `test_user_confirmation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_write_scoring.py` |
| **Line** | 27–34 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_user_confirmation():
```

**Calls:** `approx()`, `MemoryWriteScorer()`, `calculate_write_score()`

**Imports:** `pytest`, `memory.write_policy.MemoryWriteScorer`


### `test_uncertainty_penalty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_write_scoring.py` |
| **Line** | 36–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_uncertainty_penalty():
```

**Calls:** `approx()`, `MemoryWriteScorer()`, `calculate_write_score()`

**Imports:** `pytest`, `memory.write_policy.MemoryWriteScorer`


### `test_threshold_filter()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_write_scoring.py` |
| **Line** | 44–48 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_threshold_filter():
```

**Calls:** `MemoryWriteScorer()`, `calculate_write_score()`

**Imports:** `pytest`, `memory.write_policy.MemoryWriteScorer`

