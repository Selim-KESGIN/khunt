# graph_search.py
**Path:** `/home/gm/_rag_system_pro/graph_search.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `graph_manager.Neo4jManager`
- `logging`
- `re`
- `semantic_chunker.LegalStructureParser`

## Class: `GraphSearchConnector`

Knowledge Graph tabanli arama filtresi uretici.

**Methods:** 3

### `GraphSearchConnector.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_search.py` |
| **Line** | 26–32 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Calls:** `error()`, `LegalStructureParser()`, `Neo4jManager()`

**Imports:** `logging`, `re`, `graph_manager.Neo4jManager`, `semantic_chunker.LegalStructureParser`


### `GraphSearchConnector._extract_query_references()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_search.py` |
| **Line** | 34–47 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get_filtered_doc_ids()` |

**Signature:**
```python
def _extract_query_references(self, query: str) -> list[str]:
```

Kullanici sorgusundaki hukuki atıfları cikarir.

**Calls:** `extract_legal_references()`, `search()`, `append()`, `group()`

**Imports:** `logging`, `re`, `graph_manager.Neo4jManager`, `semantic_chunker.LegalStructureParser`


### `GraphSearchConnector.get_filtered_doc_ids()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/graph_search.py` |
| **Line** | 49–99 |
| **Type** | method |
| **Complexity** | 7  |

**Signature:**
```python
def get_filtered_doc_ids(self, query: str) -> list[str] | None:
```

Sorgudan yola cikarak grafi gezer ve ilgili doc_id'leri dondurur.

Eger sorguda graf filtrelemeyi gerektiren bir durum yoksa None dondurur.
(None dondurmesi vektör aramasının filtre olmadan yapılacagını belirtir).

Args:
    query: Kullanici sorgusu
    
Returns:
    List[str] veya None. (Bos liste donerse, atif yapilan sarta uyan hic karar yok demektir)

**Calls:** `execute_read()`, `any()`, `error()`, `_extract_query_references()`, `list()`, `len()`, `lower()`, `set()`, `info()`, `add()`

**Imports:** `logging`, `re`, `graph_manager.Neo4jManager`, `semantic_chunker.LegalStructureParser`

