# test_drift_monitor.py
**Path:** `/home/gm/_rag_system_pro/tests/test_drift_monitor.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `feedback.drift_monitor.EmbeddingDriftMonitor`
- `pytest`

## Functions

### `test_drift_score_identical()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_drift_monitor.py` |
| **Line** | 5–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_drift_score_identical():
```

**Calls:** `approx()`, `calculate_drift()`, `EmbeddingDriftMonitor()`

**Imports:** `pytest`, `feedback.drift_monitor.EmbeddingDriftMonitor`


### `test_drift_score_shifted()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_drift_monitor.py` |
| **Line** | 14–24 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_drift_score_shifted():
```

**Calls:** `approx()`, `calculate_drift()`, `EmbeddingDriftMonitor()`

**Imports:** `pytest`, `feedback.drift_monitor.EmbeddingDriftMonitor`


### `test_trigger_levels()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_drift_monitor.py` |
| **Line** | 26–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_trigger_levels():
```

**Calls:** `EmbeddingDriftMonitor()`, `trigger_reindex_if_needed()`

**Imports:** `pytest`, `feedback.drift_monitor.EmbeddingDriftMonitor`

