# drift_monitor.py
**Path:** `/home/gm/_rag_system_pro/feedback/drift_monitor.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `logging`
- `numpy`

## Class: `EmbeddingDriftMonitor`

**Methods:** 4

### `EmbeddingDriftMonitor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/drift_monitor.py` |
| **Line** | 14–21 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, warning_threshold: float = 0.15, critical_threshold: float = 0.25) -> None:
```

Args:
    warning_threshold: Drift skoru bu degeri gecerse uyari (Warning) verir.
    critical_threshold: Drift skoru bu degeri gecerse re-index (Critical) tetikler.

**Imports:** `logging`, `numpy`


### `EmbeddingDriftMonitor._cosine_similarity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/drift_monitor.py` |
| **Line** | 23–32 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `calculate_drift()` |

**Signature:**
```python
def _cosine_similarity(self, vec_a: np.ndarray, vec_b: np.ndarray) -> float:
```

Iki vektor arasindaki kosinus benzerligini hesaplar.

**Calls:** `norm()`, `dot()`

**Imports:** `logging`, `numpy`


### `EmbeddingDriftMonitor.calculate_drift()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/drift_monitor.py` |
| **Line** | 34–54 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_drift_score_identical()`, `test_drift_score_shifted()` |

**Signature:**
```python
def calculate_drift(self, current_vectors: list[list[float]], baseline_vectors: list[list[float]]) -> float:
```

Mevcut vektorler ile baseline arasindaki drift skorunu (0-1) hesaplar.

Drift Score = 1 - Mean Cosine Similarity

**Calls:** `min()`, `mean()`, `float()`, `_cosine_similarity()`, `max()`, `array()`

**Imports:** `logging`, `numpy`


### `EmbeddingDriftMonitor.trigger_reindex_if_needed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/drift_monitor.py` |
| **Line** | 56–70 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_trigger_levels()` |

**Signature:**
```python
def trigger_reindex_if_needed(self, tenant_id: str, drift_score: float) -> tuple[str, bool]:
```

Drift skorunu degerlendirip aksiyon (alert veya reindex) dondurur.

Returns:
    Tuple[str, bool]: (Alert Level, Reindex Required Flag)

**Calls:** `critical()`, `info()`, `warning()`

**Imports:** `logging`, `numpy`

