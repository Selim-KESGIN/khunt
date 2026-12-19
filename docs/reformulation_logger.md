# reformulation_logger.py
**Path:** `/home/gm/_rag_system_pro/feedback/reformulation_logger.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `hashlib`
- `logging`
- `time`
- `typing.Any`

## Class: `ReformulationLogger`

**Methods:** 3

### `ReformulationLogger.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/reformulation_logger.py` |
| **Line** | 15–24 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, time_window_sec: int = 30) -> None:
```

Args:
    time_window_sec: Iki sorgu arasinda max kac saniye olursa reformulation sayilir.

**Imports:** `hashlib`, `logging`, `time`, `typing.Any`


### `ReformulationLogger._anonymize_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/reformulation_logger.py` |
| **Line** | 26–33 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `log_query()` |

**Signature:**
```python
def _anonymize_query(self, query: str) -> dict[str, str]:
```

Sorguyu gizlilik icin maskeler.

**Calls:** `encode()`, `sha256()`, `hexdigest()`, `len()`

**Imports:** `hashlib`, `logging`, `time`, `typing.Any`


### `ReformulationLogger.log_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/reformulation_logger.py` |
| **Line** | 35–65 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_no_reformulation_on_first_query()`, `test_reformulation_logged()`, `test_timeout_no_reformulation()` |

**Signature:**
```python
def log_query(self, session_id: str, current_query: str, current_results_count: int) -> dict[str, Any] | None:
```

Kullanicinin yeni sorgusunu alir ve reformulation varsa dondurur/kaydeder.

**Calls:** `get()`, `info()`, `time()`, `_anonymize_query()`, `append()`

**Imports:** `hashlib`, `logging`, `time`, `typing.Any`

