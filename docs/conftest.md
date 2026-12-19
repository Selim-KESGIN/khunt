# conftest.py
**Path:** `/home/gm/_rag_system_pro/tests/conftest.py`
**Functions:** 7 | **Classes:** 0
**Chunks:** 7

---

## Imports

- `numpy`
- `os`
- `pytest`
- `tempfile`

## Functions

### `mock_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 21–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_embedder():
```

Session-scoped MockEmbedder; BGE yuklemez (3sn -> 1ms).

Returns:
    MockEmbedder: encode_documents() sabit vektor dondurur.

**Calls:** `fixture()`, `MockEmbedder()`, `array()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`


### `mock_chunker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 50–62 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_chunker():
```

Session-scoped MockChunker.

**Calls:** `fixture()`, `MockChunker()`, `MockChunk()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`


### `mock_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 70–80 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_qdrant():
```

Function-scoped MockQdrantManager; her test izole.

**Calls:** `fixture()`, `append()`, `MockQdrantManager()`, `len()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`


### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 88–104 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

Session-scoped Mock LLMService.

**Calls:** `fixture()`, `MockLLMResponse()`, `MockLLMService()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`


### `sample_kanun()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 112–121 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def sample_kanun():
```

Ornek kanun metni.

**Calls:** `fixture()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`


### `sample_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 125–127 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def sample_query():
```

Ornek arama sorgusu.

**Calls:** `fixture()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`


### `cleanup_cache_files()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/conftest.py` |
| **Line** | 135–145 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def cleanup_cache_files(tmp_path):
```

Her test sonrasi gecici cache dosyalarini temizle.

**Calls:** `join()`, `fixture()`, `exists()`, `remove()`, `gettempdir()`

**Imports:** `numpy`, `pytest`, `tempfile`, `os`

