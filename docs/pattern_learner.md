# pattern_learner.py
**Path:** `/home/gm/_rag_system_pro/feedback/pattern_learner.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `logging`

## Class: `ReformulationPatternLearner`

**Methods:** 4

### `ReformulationPatternLearner.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/pattern_learner.py` |
| **Line** | 12–14 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Imports:** `logging`


### `ReformulationPatternLearner._extract_diff()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/pattern_learner.py` |
| **Line** | 16–26 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `learn_from_logs()` |

**Signature:**
```python
def _extract_diff(self, original: str, reformulated: str) -> tuple[str, str]:
```

Iki sorgu arasindaki farkli kisimlari bulmaya calisir (Basit Heuristic).

**Calls:** `lower()`, `len()`, `strip()`

**Imports:** `logging`


### `ReformulationPatternLearner.learn_from_logs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/pattern_learner.py` |
| **Line** | 28–46 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_learn_from_logs()` |

**Signature:**
```python
def learn_from_logs(self, raw_pairs: list[tuple[str, str]]) -> dict[str, str]:
```

(Eski_Sorgu, Yeni_Sorgu) ciftlerinden kelime oruntuleri cikarir.

Args:
    raw_pairs: List of (original_query, reformulated_query)

**Calls:** `replace()`, `_extract_diff()`, `len()`, `info()`, `strip()`

**Imports:** `logging`


### `ReformulationPatternLearner.get_suggestion()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/pattern_learner.py` |
| **Line** | 48–64 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_get_suggestion()` |

**Signature:**
```python
def get_suggestion(self, query: str) -> str:
```

Ogrendigi pattern'lere gore bir sorguya genisletme onerisi sunar.

**Calls:** `lower()`, `split()`, `strip()`, `items()`

**Imports:** `logging`

