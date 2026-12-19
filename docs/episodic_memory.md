# episodic_memory.py
**Path:** `/home/gm/_rag_system_pro/memory/episodic_memory.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 11

---

## Imports

- `config.get_config`
- `conversation_memory.ConversationMemory`
- `conversation_memory.Turn`
- `dataclasses.asdict`
- `dataclasses.dataclass`
- `hashlib`
- `logging`
- `psycopg2`
- `psycopg2.extras.Json`
- `time`
- `typing.Any`
- `uuid`

## Class: `ConversationTurn`

Tek bir sohbet turunu temsil eden Episodic Memory birimi.

**Methods:** 2

### `ConversationTurn.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 33–34 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

**Calls:** `asdict()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `ConversationTurn.from_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 37–38 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `restore_session()`, `run_evaluation()`, `__deserialize_model()`, `from_json()`, `from_json()`, `from_json()`, `from_json()`, `from_json()` |

**Signature:**
```python
def from_dict(cls, data: dict[str, Any]) -> "ConversationTurn":
```

**Calls:** `cls()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


## Class: `EpisodicMemory`

Gelistirilmis Episodic Memory.

Standart ConversationMemory uzerine insa edilmistir. 
Topic drift algilama, PostgreSQL arsivleme ve JSONB
uzerinden kalicilik yetenekleri eklenmistir.

**Methods:** 7

### `EpisodicMemory.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 49–58 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, session_id: str | None = None, max_turns: int = 50) -> None:
```

Args:
    session_id: Mevcut session id, yoksa otomatik olusturulur.
    max_turns: Hafizada tutulacak aktif maksimum tur (default 50).

**Calls:** `_ensure_db_schema()`, `super()`, `__init__()`, `uuid4()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `EpisodicMemory._ensure_db_schema()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 60–79 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def _ensure_db_schema(self) -> None:
```

PostgreSQL'de gerekli tablolari (JSONB ile) hazirla.

**Calls:** `execute()`, `cursor()`, `error()`, `get_config()`, `connect()`, `commit()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `EpisodicMemory._calculate_topic_hash()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 81–84 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_topic_hash_calculation()`, `add_episodic_turn()` |

**Signature:**
```python
def _calculate_topic_hash(self, text: str) -> str:
```

Metinden basit bir hash uretir (gecici implementasyon).

**Calls:** `encode()`, `sha256()`, `hexdigest()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `EpisodicMemory.add_episodic_turn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 86–116 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_add_turn()`, `test_max_turns_limit()`, `test_feedback_record()`, `test_semantic_drift()`, `test_no_drift()`, `test_archive_trigger()` |

**Signature:**
```python
def add_episodic_turn(
```

Hem temel bellege hem de epizodik bellege tur ekle.

**Calls:** `uuid4()`, `ConversationTurn()`, `time()`, `add_turn()`, `len()`, `append()`, `_calculate_topic_hash()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `EpisodicMemory.detect_topic_drift()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 118–157 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_semantic_drift()`, `test_no_drift()` |

**Signature:**
```python
def detect_topic_drift(
```

Topic drift (konu degisimi) tespit eder.

Gercek sistemde embedder ile kosinus benzerligi ve
entity overlap jaccard similarity hesaplanir.
Burada mock bir drift mantigi (kelime kesisimi) kullanilmistir.

Args:
    new_user_message: Yeni gelen kullanici mesaji.
    semantic_threshold: Anlamsal benzerlik siniri.
    entity_threshold: Entity overlap siniri.
    
Returns:
    True ise topic drift var, False ise yok.

**Calls:** `union()`, `intersection()`, `len()`, `lower()`, `split()`, `set()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `EpisodicMemory.archive_session()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 159–190 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_session_archive_and_summary()`, `test_full_memory_pipeline()`, `test_archive_trigger()` |

**Signature:**
```python
def archive_session(self, user_id: str = "default_user") -> None:
```

Mevcut session'i veritabanina JSONB olarak arsivle.

**Calls:** `execute()`, `cursor()`, `sum()`, `get_config()`, `error()`, `Json()`, `len()`, `to_dict()`, `connect()`, `info()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`


### `EpisodicMemory.restore_session()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/episodic_memory.py` |
| **Line** | 192–224 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_restore_integrity()` |

**Signature:**
```python
def restore_session(self, session_id: str) -> bool:
```

Veritabanindan session yukle ve bellege al.

Returns:
    Basarili ise True, bulunamadiysa False.

**Calls:** `execute()`, `fetchone()`, `Turn()`, `cursor()`, `error()`, `get_config()`, `append()`, `clear()`, `connect()`, `info()`

**Imports:** `logging`, `time`, `uuid`, `dataclasses.asdict`, `dataclasses.dataclass`, `typing.Any`, `psycopg2`, `config.get_config`

