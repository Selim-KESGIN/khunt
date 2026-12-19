# test_connection_pool.py
**Path:** `/home/gm/_rag_system_pro/tests/test_connection_pool.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `ast`
- `unittest`

## Class: `TestConnectionPoolDefaults`

AST-level: pool varsayilan ayarlar.

**Methods:** 6

### `TestConnectionPoolDefaults.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connection_pool.py` |
| **Line** | 17–24 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestConnectionPoolDefaults.test_use_pool_default_true()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connection_pool.py` |
| **Line** | 26–31 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_use_pool_default_true(self):
```

use_pool varsayilan true (opt-out mantigi).

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestConnectionPoolDefaults.test_pool_min_auto_cpu()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connection_pool.py` |
| **Line** | 33–38 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_pool_min_auto_cpu(self):
```

pool_min_conn CPU cekirdek sayisina gore otomatik.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestConnectionPoolDefaults.test_pool_max_auto_cpu()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connection_pool.py` |
| **Line** | 40–45 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_pool_max_auto_cpu(self):
```

pool_max_conn CPU cekirdek sayisina gore otomatik.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestConnectionPoolDefaults.test_pipeline_uses_pool()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connection_pool.py` |
| **Line** | 47–59 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_pipeline_uses_pool(self):
```

EmbeddingPipeline DocumentSource'u PooledConnectionManager ile olusturur.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestConnectionPoolDefaults.test_env_example_has_pool_vars()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_connection_pool.py` |
| **Line** | 61–66 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_env_example_has_pool_vars(self):
```

.env.example PG_USE_POOL=true icerir.

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`

