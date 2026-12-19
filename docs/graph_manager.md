# graph_manager.py
**Path:** `/home/gm/_rag_system_pro/graph_manager.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `config.get_config`
- `logging`
- `neo4j.Driver`
- `neo4j.GraphDatabase`
- `typing.Any`
- `typing.Optional`

## Class: `Neo4jManager`

Neo4j Baglanti ve Sema Yoneticisi (Singleton Pattern).

**Methods:** 7

### `Neo4jManager.__new__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 28–32 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__new__()`, `test_chunker_none_guard()`, `test_embedder_none_guard()`, `test_qm_none_guard()`, `__new__()`, `__deepcopy__()` |

**Signature:**
```python
def __new__(cls) -> 'Neo4jManager':
```

**Calls:** `super()`, `__new__()`, `_initialize()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`


### `Neo4jManager._initialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 34–50 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__new__()`, `get_driver()`, `__new__()` |

**Signature:**
```python
def _initialize(self) -> None:
```

Driver baglantisini baslatir.

**Calls:** `driver()`, `error()`, `get_config()`, `verify_connectivity()`, `info()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`


### `Neo4jManager.get_driver()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 52–58 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `setup_schema()`, `execute_write()`, `execute_read()` |

**Signature:**
```python
def get_driver(self) -> Driver:
```

Aktif Neo4j driver'ini dondurur.

**Calls:** `RuntimeError()`, `_initialize()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`


### `Neo4jManager.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 60–65 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

Baglantiyi temiz bir sekilde kapatir.

**Calls:** `info()`, `close()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`


### `Neo4jManager.setup_schema()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 67–87 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def setup_schema(self) -> None:
```

Hukuki ontoloji (schema) icin Unique Constraint'leri olusturur.

Kanun, Madde, Karar ve Daire node'lari icin ID kısıtlamalari ekler.

**Calls:** `run()`, `error()`, `session()`, `get_driver()`, `info()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`


### `Neo4jManager.execute_write()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 89–93 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_ingest_to_neo4j()`, `execute_write()`, `integrate_with_graph()` |

**Signature:**
```python
def execute_write(self, query: str, parameters: dict[str, Any] | None = None) -> Any:
```

Cypher yazma sorgusu calistirir.

**Calls:** `run()`, `data()`, `session()`, `get_driver()`, `execute_write()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`


### `Neo4jManager.execute_read()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_manager.py` |
| **Line** | 95–99 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_filtered_doc_ids()`, `execute_read()`, `generate_rag()`, `_apply_heuristic_boosts()` |

**Signature:**
```python
def execute_read(self, query: str, parameters: dict[str, Any] | None = None) -> list[dict[str, Any]]:
```

Cypher okuma sorgusu calistirir.

**Calls:** `execute_read()`, `run()`, `data()`, `session()`, `get_driver()`

**Imports:** `logging`, `typing.Any`, `typing.Optional`, `config.get_config`, `neo4j.Driver`, `neo4j.GraphDatabase`

