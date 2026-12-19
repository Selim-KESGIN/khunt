# colbert_index.py
**Path:** `/home/gm/_rag_system_pro/colbert_index.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `logging`
- `numpy`

## Class: `ColBERTCompressor`

ColBERT matris sıkıştırma.

Args:
    method: "fp16" (varsayılan), "fp32" (sıkıştırmasız).

**Methods:** 4

### `ColBERTCompressor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/colbert_index.py` |
| **Line** | 42–44 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, method: str = "fp16") -> None:
```

**Calls:** `info()`

**Imports:** `logging`, `numpy`


### `ColBERTCompressor.compress()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/colbert_index.py` |
| **Line** | 46–62 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `main()`, `_process_document()`, `main()` |

**Signature:**
```python
def compress(self, colbert_vecs: np.ndarray) -> np.ndarray:
```

[T, 1024] float32 → sıkıştırılmış format.

Args:
    colbert_vecs: ColBERT token matrisi, shape [T, 1024], dtype float32.

Returns:
    Sıkıştırılmış matris (fp16 ise [T, 1024] float16).

**Calls:** `zeros()`, `astype()`

**Imports:** `logging`, `numpy`


### `ColBERTCompressor.decompress()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/colbert_index.py` |
| **Line** | 64–74 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def decompress(self, compressed: np.ndarray) -> np.ndarray:
```

Sıkıştırılmış → [T, 1024] float32.

**Calls:** `zeros()`, `astype()`

**Imports:** `logging`, `numpy`


### `ColBERTCompressor.estimate_disk_usage()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/colbert_index.py` |
| **Line** | 77–108 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def estimate_disk_usage(
```

Tahmini disk kullanımı.

Args:
    num_chunks: Toplam chunk sayısı.
    avg_tokens_per_chunk: Chunk başına ortalama token.
    method: Sıkıştırma metodu.

Returns:
    {"raw_gb": float, "compressed_gb": float, "ratio": float}

**Calls:** `round()`

**Imports:** `logging`, `numpy`

