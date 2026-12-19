# test_config.py
**Path:** `/home/gm/_rag_system_pro/tests/test_config.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `config.get_config`
- `os`
- `sys`

## Class: `TestConfig`

Config modulu test sinifi.

**Methods:** 8

### `TestConfig.test_config_import()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 26–33 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_config_import(self) -> None:
```

Config modulu import edilebilmeli.

Raises:
    AssertionError: Import basarisiz olursa.

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_config_singleton()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 35–46 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_config_singleton(self) -> None:
```

Config singleton davranis gostermeli.

Ayni instance donmeli.

Raises:
    AssertionError: Farkli instance donerse.

**Calls:** `get_config()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_config_has_required_sections()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 48–64 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_config_has_required_sections(self) -> None:
```

Config gerekli bolumleri icermeli.

Beklenen: db, qdrant, embedder, chunker, pipeline, app, reranker

Raises:
    AssertionError: Eksik bolum varsa.

**Calls:** `get_config()`, `hasattr()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_db_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 66–81 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_db_config(self) -> None:
```

DB config validasyonu.

Beklenen: host, port, database, user, password alanlari.

Raises:
    AssertionError: Eksik veya gecersiz alan varsa.

**Calls:** `get_config()`, `hasattr()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_qdrant_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 83–94 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_qdrant_config(self) -> None:
```

Qdrant config validasyonu.

Raises:
    AssertionError: Eksik alan varsa.

**Calls:** `get_config()`, `hasattr()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_bge_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 96–107 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_bge_config(self) -> None:
```

BGE config validasyonu.

Raises:
    AssertionError: Eksik alan varsa.

**Calls:** `get_config()`, `hasattr()`, `len()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_chunking_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 109–120 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_chunking_config(self) -> None:
```

Chunking config validasyonu.

Raises:
    AssertionError: Eksik alan varsa.

**Calls:** `get_config()`, `hasattr()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`


### `TestConfig.test_config_repr()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_config.py` |
| **Line** | 122–131 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_config_repr(self) -> None:
```

Config __repr__ calismali.

Raises:
    AssertionError: repr bos donerse.

**Calls:** `get_config()`, `repr()`, `len()`

**Imports:** `os`, `sys`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`, `config.get_config`

