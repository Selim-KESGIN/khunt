# test_embedder.py
**Path:** `/home/gm/_rag_system_pro/tests/test_embedder.py`
**Functions:** 6 | **Classes:** 1
**Chunks:** 11

---

## Imports

- `numpy`

## Functions

### `test_encode_single_returns_1024_dim_vector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 31–37 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_encode_single_returns_1024_dim_vector():
```

encode_single 1024-boyutlu vektor dondurur.

**Calls:** `MockEmbedder()`, `encode_single()`, `isinstance()`

**Imports:** `numpy`


### `test_encode_documents_returns_batch_vectors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 40–44 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_encode_documents_returns_batch_vectors():
```

encode_documents batch vektor dondurur.

**Calls:** `MockEmbedder()`, `encode_documents()`

**Imports:** `numpy`


### `test_encode_empty_list_returns_empty_array()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 47–51 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_encode_empty_list_returns_empty_array():
```

Bos liste bos array dondurur.

**Calls:** `MockEmbedder()`, `encode_documents()`

**Imports:** `numpy`


### `test_health_returns_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 54–58 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_returns_ok():
```

health() ok status dondurur.

**Calls:** `MockEmbedder()`, `health()`

**Imports:** `numpy`


### `test_deterministic_counter()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 61–66 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_deterministic_counter():
```

Farkli cagrilar farkli sonuc verir.

**Calls:** `MockEmbedder()`, `encode_single()`, `array_equal()`

**Imports:** `numpy`


### `test_all_finite_values()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 69–73 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_all_finite_values():
```

Tum degerler finite olmali.

**Calls:** `MockEmbedder()`, `encode_documents()`, `isfinite()`, `all()`

**Imports:** `numpy`


## Class: `MockEmbedder`

BGE3Embedder mock'u; 1ms'de calisir.

**Methods:** 4

### `MockEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 15–19 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(self, texts, batch_size=32):
```

**Calls:** `len()`, `astype()`, `randn()`, `seed()`

**Imports:** `numpy`


### `MockEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 21–22 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> list[float]:
```

**Calls:** `encode_documents()`

**Imports:** `numpy`


### `MockEmbedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 24–25 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self):
```

**Imports:** `numpy`


### `MockEmbedder.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_embedder.py` |
| **Line** | 27–28 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self):
```

**Imports:** `numpy`

