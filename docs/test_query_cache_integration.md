# test_query_cache_integration.py
**Path:** `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `ast`
- `unittest`

## Class: `TestQueryCacheIntegration`

AST-level: QueryCache entegrasyon dogrulama.

**Methods:** 7

### `TestQueryCacheIntegration.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 18–25 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestQueryCacheIntegration.test_hybrid_search_init_accepts_metrics_collector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 27–35 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_hybrid_search_init_accepts_metrics_collector(self):
```

HybridSearchEngine.__init__ metrics_collector parametresi alir.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestQueryCacheIntegration.test_search_records_cache_hit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 37–43 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_search_records_cache_hit(self):
```

search() record_cache_hit cagirir.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestQueryCacheIntegration.test_search_records_cache_miss()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 45–51 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_search_records_cache_miss(self):
```

search() record_cache_miss cagirir.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestQueryCacheIntegration.test_backend_creates_metrics_collector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 53–56 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_backend_creates_metrics_collector(self):
```

reflex_ui/backend.py MetricsCollector import eder ve kullanir.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestQueryCacheIntegration.test_query_cache_lazy_init()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 58–65 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_query_cache_lazy_init(self):
```

_get_query_cache() lazy initialization yapar.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestQueryCacheIntegration.test_cache_compute_key_used()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_cache_integration.py` |
| **Line** | 67–72 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_cache_compute_key_used(self):
```

search() cache.compute_key cagirir.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`

