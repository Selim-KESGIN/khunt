# ttl_eviction.py
**Path:** `/home/gm/_rag_system_pro/memory/ttl_eviction.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `config.get_config`
- `logging`
- `math`
- `psycopg2`
- `time`

## Class: `MemoryEviction`

Relevance skoruna gore Garbage Collection yapar.

**Methods:** 4

### `MemoryEviction.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/ttl_eviction.py` |
| **Line** | 19–27 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, half_life_hours: float = 168.0, eviction_threshold: float = 0.2) -> None:
```

Args:
    half_life_hours: Bilginin recency degerinin yariya inme suresi (Default: 1 hafta).
    eviction_threshold: Relevance skoru bu degerin altina duserse silinir.

**Calls:** `_ensure_columns()`

**Imports:** `logging`, `math`, `time`, `psycopg2`, `config.get_config`


### `MemoryEviction._ensure_columns()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/ttl_eviction.py` |
| **Line** | 29–43 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()` |

**Signature:**
```python
def _ensure_columns(self) -> None:
```

semantic_facts tablosuna soft delete kolonlarini ekler.

**Calls:** `execute()`, `cursor()`, `error()`, `get_config()`, `connect()`, `commit()`

**Imports:** `logging`, `math`, `time`, `psycopg2`, `config.get_config`


### `MemoryEviction.calculate_relevance()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/ttl_eviction.py` |
| **Line** | 45–59 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_relevance_decay()`, `run_garbage_collection()` |

**Signature:**
```python
def calculate_relevance(self, access_count: int, age_hours: float, importance: float) -> float:
```

Relevance (Alakalilik) skorunu hesaplar.

relevance = (access_count * 0.4) + (recency * 0.3) + (importance * 0.3)
recency = exp(-age_hours / half_life)

**Calls:** `exp()`, `min()`

**Imports:** `logging`, `math`, `time`, `psycopg2`, `config.get_config`


### `MemoryEviction.run_garbage_collection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/ttl_eviction.py` |
| **Line** | 61–116 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_garbage_collection()` |

**Signature:**
```python
def run_garbage_collection(self) -> dict[str, int]:
```

Tüm faktler üzerinde gezinerek soft ve hard delete isyemlerini uygular.

Returns:
    Dict: {"soft_deleted": int, "hard_deleted": int}

**Calls:** `execute()`, `cursor()`, `fetchall()`, `error()`, `get_config()`, `calculate_relevance()`, `append()`, `time()`, `connect()`, `len()`

**Imports:** `logging`, `math`, `time`, `psycopg2`, `config.get_config`

