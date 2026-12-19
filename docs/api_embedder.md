# api_embedder.py
**Path:** `/home/gm/_rag_system_pro/api_embedder.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 9

---

## Imports

- `dataclasses.dataclass`
- `interfaces.EmbedderInterface`
- `logging`
- `numpy`
- `openai`
- `os`
- `time`
- `typing.Any`

## Class: `APIEmbedder`

OpenAI API tabanli embedder (FAZ 2.10 fallback).

Implements EmbedderInterface; BGE-M3, ONNX, E5-small hepsi
basarisiz oldugunda son çare olarak devreye girer.

Vektor boyutu farkliligi:
    - text-embedding-3-small: 1536 dim
    - text-embedding-3-large: 3072 dim
    - BGE-M3: 1024 dim
Cross-model arama yapilacaksa dimensionality reduction veya
ayrı collection kullanilmalidir. Bu embedder tek basina kullanim
icin tasarlanmistir (fallback scenario).

Thread-Safety:
    OpenAI client thread-safe'

**Methods:** 7

### `APIEmbedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 84–119 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `APIEmbedderConfig()`, `OpenAI()`, `getenv()`, `RuntimeError()`, `warning()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


### `APIEmbedder._retry_with_backoff()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 121–162 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `encode_documents()` |

**Signature:**
```python
def _retry_with_backoff(self, func, *args, **kwargs):
```

Exponential backoff retry wrapper.

OpenAI rate limit (429) ve transient network hatalarinda
otomatik retry. Her deneme arasi bekleme 2 katina cikar.

Args:
    func: Cagrılacak fonksiyon.
    *args, **kwargs: Fonksiyon argumanlari.

Returns:
    Any: Fonksiyon donus degeri.

Raises:
    RuntimeError: Tum retry'ler basarisiz olursa.

**Calls:** `sleep()`, `type()`, `any()`, `str()`, `RuntimeError()`, `lower()`, `range()`, `func()`, `warning()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


### `APIEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 164–211 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(self, texts: list[str]) -> np.ndarray:
```

Dokumanlari OpenAI API ile embed et.

Args:
    texts: Dokuman metinleri listesi.

Returns:
    np.ndarray: (N, D) boyutlu embedding matrisi.
                D = 1536 (text-embedding-3-small) veya
                D = 3072 (text-embedding-3-large).

Performance:
    ~100-500ms/batch (network latency); OpenAI sunucu tarafi
    inference ~10-50ms. Toplam throughput: ~100-300 doc/s.

Side Effects:
    OpenAI API'ye HTTP cagrisi yapar; rate limit tuketir.
    Maliyet: ~$0.02 / 1K tokens (text-embeddi

**Calls:** `extend()`, `_retry_with_backoff()`, `zeros()`, `create()`, `len()`, `range()`, `info()`, `array()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


### `APIEmbedder.encode_queries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 213–219 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_embedder()` |

**Signature:**
```python
def encode_queries(self, queries: list[str]) -> np.ndarray:
```

Sorgulari embed et (encode_documents ile ayni).

OpenAI embedding API query/document ayrimi yapmaz;
ayni endpoint kullanilir.

**Calls:** `encode_documents()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


### `APIEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 221–231 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

Tek metin embed et.

Args:
    text: Metin.
    is_query: Query instruction eklemez (OpenAI'da fark yok).

Returns:
    np.ndarray: (D,) boyutlu vektor.

**Calls:** `encode_documents()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


### `APIEmbedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 233–239 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

API client kaynaklarini temizle.

OpenAI client stateless oldugundan bellek temizligi minimaldir.

**Calls:** `info()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


### `APIEmbedder.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_embedder.py` |
| **Line** | 241–264 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

API saglik kontrolu.

Returns:
    Dict: status, model, vector_dim, api_base (maske).

**Calls:** `str()`, `type()`, `replace()`, `len()`, `encode_single()`

**Imports:** `logging`, `os`, `time`, `dataclasses.dataclass`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `openai`


## Class: `APIEmbedderConfig`

API Embedder yapilandirmasi.

Attributes:
    api_key: OpenAI API anahtari.
    model_name: Embedding model adi.
    api_base: Custom base URL (varsayilan: OpenAI official).
    max_retries: Rate limit / network hatasi durumunda retry sayisi.
    base_delay: Ilk retry bekleme suresi (saniye).
    request_timeout: API cagrisi timeout (saniye).
    batch_size: Tek API cagrisinda max dokuman sayisi (OpenAI limit: 2048).

**Methods:** 0
