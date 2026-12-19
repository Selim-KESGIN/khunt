# write_policy.py
**Path:** `/home/gm/_rag_system_pro/memory/write_policy.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `logging`

## Class: `MemoryWriteScorer`

Bellege yazim karari icin skor hesaplama motoru.

**Methods:** 4

### `MemoryWriteScorer.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/write_policy.py` |
| **Line** | 14–19 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, write_threshold: float = 0.6) -> None:
```

Args:
    write_threshold: Bu skorun uzerindeki bilgiler otomatik yazilir.

**Imports:** `logging`


### `MemoryWriteScorer._calculate_importance()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/write_policy.py` |
| **Line** | 21–45 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_importance_calculation()`, `calculate_write_score()` |

**Signature:**
```python
def _calculate_importance(self, fact_text: str, source_type: str, legal_refs_count: int) -> float:
```

Metnin ve kaynagin onemini hesaplar.

**Calls:** `len()`, `min()`, `split()`, `upper()`

**Imports:** `logging`


### `MemoryWriteScorer.calculate_write_score()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/write_policy.py` |
| **Line** | 47–93 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_recurrence_boost()`, `test_user_confirmation()`, `test_uncertainty_penalty()`, `test_threshold_filter()`, `test_full_memory_pipeline()` |

**Signature:**
```python
def calculate_write_score(
```

Verilen bilgi parcasi icin yazim skorunu hesaplar.

Formula:
(importance * 0.3) + (recurrence * 0.2) + (user_confirmation * 0.3) + 
(temporal_persistence * 0.1) - (uncertainty * 0.1)

**Calls:** `max()`, `min()`, `_calculate_importance()`

**Imports:** `logging`


### `MemoryWriteScorer.requires_user_confirmation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/write_policy.py` |
| **Line** | 95–104 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_inference_flag()`, `test_confirmation_required()` |

**Signature:**
```python
def requires_user_confirmation(self, score: float, is_inferred: bool = True) -> bool:
```

Kullanici onayi gerekip gerekmedigine karar verir.

- Eger model kendi cikardiysa (is_inferred = True) ve skor < threshold ise onay gerekir.
- Zaten user confirmed ise (is_inferred = False) onay gerekmez.

**Imports:** `logging`

