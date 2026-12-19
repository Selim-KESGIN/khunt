# test_embedding_cache_persist.py
**Path:** `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `ast`
- `unittest`

## Class: `TestEmbeddingCachePersist`

AST-level: disk persistence.

**Methods:** 6

### `TestEmbeddingCachePersist.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py` |
| **Line** | 18–21 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestEmbeddingCachePersist.test_load_from_disk_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py` |
| **Line** | 23–30 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_load_from_disk_method(self):
```

_load_from_disk() metodu mevcut.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestEmbeddingCachePersist.test_save_to_disk_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py` |
| **Line** | 32–39 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_save_to_disk_method(self):
```

save_to_disk() metodu mevcut.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestEmbeddingCachePersist.test_persist_path_in_init()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py` |
| **Line** | 41–51 |
| **Type** | method |
| **Complexity** | 7  |

**Signature:**
```python
def test_persist_path_in_init(self):
```

EmbeddingCache.__init__ persist_path parametresi alir.

**Calls:** `assertIn()`, `walk()`, `fail()`, `isinstance()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestEmbeddingCachePersist.test_bge_uses_persist_env()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py` |
| **Line** | 53–56 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_bge_uses_persist_env(self):
```

BGE3Embedder BGE_CACHE_PERSIST_PATH cevre degiskenini kullanir.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestEmbeddingCachePersist.test_clear_removes_disk()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedding_cache_persist.py` |
| **Line** | 58–66 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_clear_removes_disk(self):
```

clear() metodu disk dosyasini da siler.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `unittest`

