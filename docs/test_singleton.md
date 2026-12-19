# test_singleton.py
**Path:** `/home/gm/_rag_system_pro/tests/test_singleton.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `ast`
- `unittest`

## Class: `TestRAGBackendSingleton`

AST-level test: source code yapisi dogrulanir.

**Methods:** 8

### `TestRAGBackendSingleton.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 18–34 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `read()`, `open()`, `walk()`, `isinstance()`, `RuntimeError()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_class_variables_exist()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 36–42 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_class_variables_exist(self):
```

Class-level singleton degiskenleri tanimlanmis.

**Calls:** `assertIn()`, `dump()`, `join()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_get_embedder_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 44–46 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_embedder_method(self):
```

_get_embedder() singleton lazy-init metodu var.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_get_qdrant_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 48–50 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_get_qdrant_method(self):
```

_get_qdrant() singleton lazy-init metodu var.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_no_embedder_unload_in_finally()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 52–66 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_no_embedder_unload_in_finally(self):
```

finally blogunda embedder.unload() ve qm.disconnect() YOK.

**Calls:** `assertNotIn()`, `join()`, `walk()`, `isinstance()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_engine_close_in_finally()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 68–77 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_engine_close_in_finally(self):
```

finally blogunda engine.close() VAR (reranker cache temizlik).

**Calls:** `join()`, `assertTrue()`, `walk()`, `isinstance()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_import_threading()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 79–95 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_import_threading(self):
```

threading modulu import edilmis.

**Calls:** `isinstance()`, `walk()`, `any()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestRAGBackendSingleton.test_search_uses_singleton_getters()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_singleton.py` |
| **Line** | 97–111 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_search_uses_singleton_getters(self):
```

search() metodu _get_embedder()/_get_qdrant() cagiriyor.

**Calls:** `assertIn()`, `assertNotIn()`, `assertIsNotNone()`, `isinstance()`, `dump()`

**Imports:** `ast`, `unittest`

