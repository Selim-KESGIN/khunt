# semantic_memory.py
**Path:** `/home/gm/_rag_system_pro/memory/semantic_memory.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 10

---

## Imports

- `config.get_config`
- `dataclasses.asdict`
- `dataclasses.dataclass`
- `dataclasses.field`
- `graph_manager.Neo4jManager`
- `json`
- `llm_service.LLMService`
- `logging`
- `psycopg2`
- `psycopg2.sql`
- `re`
- `time`
- `typing.Any`
- `uuid`

## Class: `Fact`

Tek bir bilgi parcasini (triple) temsil eder.

**Methods:** 2

### `Fact.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 36–37 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

**Calls:** `asdict()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `Fact.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 40–41 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, data: dict[str, Any]) -> "Fact":
```

**Calls:** `cls()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


## Class: `SemanticMemory`

Semantik (Uzun Vadeli) Bilgi Hafizasi.

**Methods:** 6

### `SemanticMemory.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 47–48 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self) -> None:
```

**Calls:** `_ensure_db_schema()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `SemanticMemory._ensure_db_schema()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 50–75 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def _ensure_db_schema(self) -> None:
```

PostgreSQL'de semantic_facts tablosunu hazirla.

**Calls:** `execute()`, `cursor()`, `error()`, `get_config()`, `connect()`, `commit()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `SemanticMemory.add_fact()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 77–118 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_add_fact()`, `test_fact_deduplication()` |

**Signature:**
```python
def add_fact(
```

Yeni fact ekle. Ayni triple varsa guven skoru ve erisim guncellenir.

**Calls:** `Fact()`, `execute()`, `fetchone()`, `cursor()`, `error()`, `get_config()`, `time()`, `connect()`, `lower()`, `commit()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `SemanticMemory.query_facts()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 120–164 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `test_query_facts()` |

**Signature:**
```python
def query_facts(self, subject: str | None = None, predicate: str | None = None, object_: str | None = None) -> list[Fact]:
```

Verilen SPO parametreleriyle fact aramasi yapar.

**Calls:** `Fact()`, `execute()`, `join()`, `cursor()`, `fetchall()`, `error()`, `get_config()`, `SQL()`, `tuple()`, `time()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `SemanticMemory.integrate_with_graph()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 170–224 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_fact_to_graph()`, `test_conflict_resolution()` |

**Signature:**
```python
def integrate_with_graph(self, fact: Fact) -> Fact | None:
```

Fact'i Neo4j grafina yazar veya cakisiyorsa otorite sirasina gore gunceller.

Authority: graph > llm > user (kurala gore).

**Calls:** `get()`, `error()`, `upper()`, `replace()`, `len()`, `execute_write()`, `info()`, `Neo4jManager()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`


### `SemanticMemory.verify_fact()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/semantic_memory.py` |
| **Line** | 230–299 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_entailment_pass()`, `test_contradiction_detection()`, `test_user_confirmed_skip()` |

**Signature:**
```python
def verify_fact(self, fact: Fact, source_context: str) -> dict[str, Any]:
```

LLM kullanarak fact'in kaynak metin tarafindan dogrulanmasi (Entailment).

Isabetlilik ana oncelik oldugu icin LLMService kullanilir.

Returns:
    Dict: {fact_id, entailment_score, contradiction_flag, source_doc_id}

**Calls:** `loads()`, `group()`, `get()`, `error()`, `generate()`, `float()`, `bool()`, `LLMService()`, `search()`

**Imports:** `json`, `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`

