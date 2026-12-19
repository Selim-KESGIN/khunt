# storage.py
**Path:** `/home/gm/_rag_system_pro/feedback/storage.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `config.get_config`
- `hashlib`
- `json`
- `logging`
- `psycopg2`
- `time`
- `typing.Any`

## Class: `FeedbackStorage`

**Methods:** 4

### `FeedbackStorage.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/storage.py` |
| **Line** | 17–18 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `_ensure_db_schema()`

**Imports:** `json`, `logging`, `time`, `typing.Any`, `psycopg2`, `config.get_config`, `hashlib`


### `FeedbackStorage._ensure_db_schema()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/storage.py` |
| **Line** | 20–41 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def _ensure_db_schema(self) -> None:
```

**Calls:** `execute()`, `cursor()`, `error()`, `get_config()`, `connect()`, `commit()`

**Imports:** `json`, `logging`, `time`, `typing.Any`, `psycopg2`, `config.get_config`, `hashlib`


### `FeedbackStorage.save_feedback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/storage.py` |
| **Line** | 43–72 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_save_feedback()`, `receive_feedback()`, `feedback_endpoint()` |

**Signature:**
```python
def save_feedback(self, data: dict[str, Any]) -> bool:
```

Feedback verisini DB'ye kaydeder.

**Calls:** `execute()`, `sha256()`, `get()`, `cursor()`, `error()`, `get_config()`, `encode()`, `hexdigest()`, `time()`, `connect()`

**Imports:** `json`, `logging`, `time`, `typing.Any`, `psycopg2`, `config.get_config`, `hashlib`


### `FeedbackStorage.get_aggregated_metrics()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/storage.py` |
| **Line** | 74–102 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_aggregation()` |

**Signature:**
```python
def get_aggregated_metrics(self) -> dict[str, Any]:
```

Basit metrikleri ceker (Aggregation).

**Calls:** `execute()`, `fetchone()`, `cursor()`, `error()`, `get_config()`, `connect()`

**Imports:** `json`, `logging`, `time`, `typing.Any`, `psycopg2`, `config.get_config`, `hashlib`

