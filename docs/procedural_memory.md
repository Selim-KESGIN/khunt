# procedural_memory.py
**Path:** `/home/gm/_rag_system_pro/memory/procedural_memory.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 10

---

## Imports

- `config.get_config`
- `dataclasses.asdict`
- `dataclasses.dataclass`
- `dataclasses.field`
- `logging`
- `psycopg2`
- `re`
- `time`
- `typing.Any`

## Class: `Policy`

Sistem kurali veya politikasi.

**Methods:** 2

### `Policy.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 31–32 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

**Calls:** `asdict()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `Policy.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 35–36 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, data: dict[str, Any]) -> "Policy":
```

**Calls:** `cls()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


## Class: `ProceduralMemory`

Procedural (Surec) Hafizasi ve Policy Execution Engine.

**Methods:** 6

### `ProceduralMemory.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 42–44 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `_ensure_db_schema()`, `_seed_default_policies()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `ProceduralMemory._ensure_db_schema()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 46–67 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def _ensure_db_schema(self) -> None:
```

PostgreSQL'de procedural_policies tablosunu hazirla.

**Calls:** `execute()`, `cursor()`, `error()`, `get_config()`, `connect()`, `commit()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `ProceduralMemory._seed_default_policies()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 69–102 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()` |

**Signature:**
```python
def _seed_default_policies(self) -> None:
```

Varsayilan kurallari (seed) sisteme ekler.

**Calls:** `add_policy()`, `Policy()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `ProceduralMemory.add_policy()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 104–123 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_add_policy()`, `_seed_default_policies()` |

**Signature:**
```python
def add_policy(self, policy: Policy) -> None:
```

Yeni policy ekler veya mevcutsa gunceller (upsert).

**Calls:** `execute()`, `cursor()`, `error()`, `get_config()`, `connect()`, `commit()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `ProceduralMemory.get_active_policies()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 125–142 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_policy_priority_and_version()`, `execute_policies()` |

**Signature:**
```python
def get_active_policies(self) -> list[Policy]:
```

Tüm aktif kurallari öncelik sırasına göre getirir.

**Calls:** `execute()`, `cursor()`, `fetchall()`, `error()`, `get_config()`, `connect()`, `Policy()`, `append()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `ProceduralMemory.execute_policies()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/procedural_memory.py` |
| **Line** | 148–193 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `test_match_policy_by_query()`, `test_match_policy_by_state()`, `test_policy_chain_and_break()` |

**Signature:**
```python
def execute_policies(self, query: str, context_state: dict[str, Any]) -> list[dict[str, Any]]:
```

Mevcut duruma ve sorguya bakarak calisan kurallari yurutur.

Args:
    query: Kullanici sorgusu.
    context_state: Sistem durumu (flags, skorlar vb).
    
Returns:
    List[Dict]: Tetiklenen kural ve uygulanan aksiyon listesi (Audit Log).

**Calls:** `join()`, `info()`, `items()`, `time()`, `get_active_policies()`, `search()`, `append()`

**Imports:** `logging`, `re`, `time`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`

