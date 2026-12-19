# bge_embedder.py
**Path:** `/home/gm/_rag_system_pro/bge_embedder.py`
**Functions:** 1 | **Classes:** 6
**Chunks:** 60

---

## Imports

- `FlagEmbedding.BGEM3FlagModel`
- `bitsandbytes`
- `collections.OrderedDict`
- `concurrent.futures.ThreadPoolExecutor`
- `config.get_config`
- `dataclasses.dataclass`
- `dataclasses.field`
- `disk_cache.DiskCache`
- `gc`
- `interfaces.EmbedderInterface`
- `logging`
- `numpy`
- `os`
- `pickle`
- `sqlite3`
- `threading`
- `time`
- `torch`
- `torch.cuda`
- `transformers.AutoModel`
- `transformers.AutoTokenizer`
- `transformers.BitsAndBytesConfig`
- `typing.Any`
- `warnings`

## Functions

### `test_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1472–1529 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def test_embedder():
```

Embedder'i test et

**Calls:** `get_memory_stats()`, `encode_queries()`, `mean()`, `BGE3Embedder()`, `encode_documents()`, `items()`, `time()`, `len()`, `print()`, `unload()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


## Class: `BGE3Embedder`

BGE-M3 Embedding uretici.

Kullanim:
    embedder = BGE3Embedder()
    
    # Dokuman embedding
    doc_vectors = embedder.encode_documents(["metin1", "metin2", ...])
    
    # Query embedding
    query_vectors = embedder.encode_queries(["sorgu1", "sorgu2", ...])

**Methods:** 20

### `BGE3Embedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 516–607 |
| **Type** | method |
| **Complexity** | 19 ⚠️ |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `is_available()`, `getattr()`, `get_config()`, `GPUMemoryMonitor()`, `EmbeddingCache()`, `getenv()`, `lower()`, `info()`, `Lock()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.warm_up()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 609–650 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()` |

**Signature:**
```python
def warm_up(self) -> float:
```

Modeli onceden yukle ve dummy forward pass ile GPU cache'leri isit.

Ilk embedding cagrisindaki gecikmeyi ortadan kaldirir.
Init sirasinda cagrilmali veya uygulama baslangicinda tetiklenmeli.

Optimizasyonlar:
- CUDA kernel pre-warm: kucuk matmul ile temel kernel'ler derlenir
- max_length=16: warm-up icin yeterli, gereksiz compute'u azaltir
- cudnn.benchmark: sonraki forward pass'ler icin en iyi kernel secilir

Returns:
    float: Warm-up suresi (saniye).

**Calls:** `to()`, `randn()`, `items()`, `time()`, `tokenizer()`, `no_grad()`, `model()`, `transpose()`, `info()`, `_load_model()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._determine_device()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 652–660 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_load_model()` |

**Signature:**
```python
def _determine_device(self) -> torch.device:
```

Determine target device: cuda or cpu with fallback logic.

**Calls:** `is_available()`, `device()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._load_tokenizer()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 662–683 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_load_model_weights()` |

**Signature:**
```python
def _load_tokenizer(self):
```

Tokenizer'i yukle, mumkunse pickle cache kullan (~0.3s vs ~1.0s).

**Calls:** `join()`, `exists()`, `from_pretrained()`, `open()`, `load()`, `dump()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._load_model_weights()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 685–742 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `_load_model()` |

**Signature:**
```python
def _load_model_weights(self, device: torch.device) -> None:
```

Load model and tokenizer from pretrained, with optional INT8 quantization.

Fast path: GPU'da precompiled fp16 torch dosyasindan direkt yukleme.
Tokenizer pickle cache (~0.3s) + paralel model yukleme → ~0.6s total.
Precompiled dosyalar yoksa otomatik olusturulur.

**Calls:** `result()`, `to()`, `join()`, `submit()`, `exists()`, `from_pretrained()`, `error()`, `BitsAndBytesConfig()`, `_load_tokenizer()`, `info()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._ensure_precompiled()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 744–757 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_load_model_weights()` |

**Signature:**
```python
def _ensure_precompiled(self, fast_path: str) -> None:
```

Precompiled fp16 model dosyasini olustur (tek seferlik, ~5s).

**Calls:** `to()`, `half()`, `from_pretrained()`, `eval()`, `info()`, `save()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._configure_gpu()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 759–788 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `_load_model()` |

**Signature:**
```python
def _configure_gpu(self, device: torch.device) -> None:
```

Multi-GPU DataParallel + FP16 + VRAM logging.

**Calls:** `half()`, `memory_allocated()`, `device_count()`, `get_device_properties()`, `range()`, `eval()`, `info()`, `DataParallel()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._load_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 790–822 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `warm_up()`, `_load_model()`, `encode_all()` |

**Signature:**
```python
def _load_model(self):
```

Modeli lazy-load (thread-safe, double-checked locking).

**Calls:** `error()`, `time()`, `_load_model_weights()`, `_determine_device()`, `_configure_gpu()`, `info()`, `_load_model()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._tokenize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 824–835 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_safe_encode()` |

**Signature:**
```python
def _tokenize(self, texts: list[str]) -> dict[str, torch.Tensor]:
```

Metinleri tokenize et

**Calls:** `tokenizer()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._compute_embeddings()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 837–865 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_safe_encode()` |

**Signature:**
```python
def _compute_embeddings(
```

Tokenize edilmis input'tan embedding hesapla.
BGE-M3: CLS token son hidden state'ini al.

**Calls:** `numpy()`, `to()`, `items()`, `float()`, `cpu()`, `no_grad()`, `autocast()`, `model()`, `where()`, `norm()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._safe_encode()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 867–1029 |
| **Type** | method |
| **Complexity** | 22 ⚠️ |
| **Called by** | `_safe_encode()`, `_encode_with_cache()` |

**Signature:**
```python
def _safe_encode(self, texts: list[str], _oom_retry_count: int = 0) -> np.ndarray:
```

Guvenli encoding: OOM durumunda otomatik batch size dusur.

Bu metod defansif programlama prensipleriyle tasarlanmistir:
- VRAM durumuna gore batch size otomatik ayarlanir.
- OOM (Out of Memory) aninda batch yariya dusurulerek retry yapilir.
- GPU tamamen yetersizse CPU'ya fallback yapilir (bir kez).
- Sonsuz recursion engellenir; max 1 kez CPU fallback yapilabilir.

Args:
    texts: Embedding'e cevrilecek metin listesi.
    _oom_retry_count: Internal counter; disaridan cagrilmamali.

**Calls:** `int()`, `split()`, `append()`, `_compute_embeddings()`, `str()`, `min()`, `error()`, `getattr()`, `len()`, `range()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder._encode_with_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1035–1112 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `encode_documents()`, `encode_queries()`, `encode_single()`, `encode_chunks()` |

**Signature:**
```python
def _encode_with_cache(
```

Cache-aware embedding: hit olanlari cache'den, miss olanlari modelden al.

Bu private metod encode_documents, encode_queries ve encode_chunks
tarafindan kullanilir; cache mantigini tek bir noktada birlestirir.

Args:
    texts: Embedding'e cevrilecek metin listesi.
    is_query: True ise query instruction cache key'e dahil edilir.
              Bu, ayni metnin query ve doc embedding'inin ayrilmasini
              saglar (instruction farkli vektor uretir).

Returns:
    (N, 1024) boyutlu embeddin

**Calls:** `get_batch()`, `put_batch()`, `_safe_encode()`, `list()`, `len()`, `debug()`, `enumerate()`, `append()`, `compute_key()`, `vstack()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1114–1129 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(self, texts: list[str]) -> np.ndarray:
```

Dokumanlari embedding'e cevir (cache-aware).

Args:
    texts: Dokuman metinleri listesi.

Returns:
    (N, 1024) boyutlu normalize edilmis embedding matrisi.

Critical Notes:
    - Cache aktifse once cache kontrol edilir (P0-1).
    - Cache devre disi ise direkt model inference yapilir.
    - Ayni dokuman tekrar isleniyorsa ~%40-60 hiz artisi.

**Calls:** `_encode_with_cache()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.encode_queries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1131–1146 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_embedder()` |

**Signature:**
```python
def encode_queries(self, queries: list[str]) -> np.ndarray:
```

Sorgulari embedding'e cevir (cache-aware, instruction prepended).

Args:
    queries: Sorgu metinleri listesi.

Returns:
    (N, 1024) boyutlu normalize edilmis embedding matrisi.

Critical Notes:
    - Query embedding cache key, instruction + query metninden
      uretilir; bu, ayni metnin query ve doc embedding'inin
      farkli cache entry'leri olmasini saglar.

**Calls:** `_encode_with_cache()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1148–1159 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

Tek metin embedding (cache-aware).

Args:
    text: Metin.
    is_query: True ise query instruction ekle.

Returns:
    (1024,) boyutlu vektor.

**Calls:** `_encode_with_cache()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.encode_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1161–1181 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def encode_chunks(
```

Chunk listesini embedding'e cevir (cache-aware).

Args:
    chunks: semantic_chunker.Chunk listesi veya metin listesi.
    is_query: True ise query instruction ekle.

Returns:
    (N, 1024) boyutlu embedding matrisi.

**Calls:** `str()`, `hasattr()`, `_encode_with_cache()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.get_memory_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1183–1211 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `health()`, `test_embedder()`, `health()` |

**Signature:**
```python
def get_memory_stats(self) -> dict[str, Any]:
```

Mevcut bellek kullanim ve cache istatistikleri.

Returns:
    Dict: device, model_loaded, fallback_to_cpu, VRAM istatistikleri
          (GPU aktifse), ve cache istatistikleri (cache aktifse).

Security:
    DSN veya sifre icermez; sadece runtime istatistikleri.

**Calls:** `str()`, `memory_allocated()`, `get_device_properties()`, `round()`, `get_stats()`, `memory_reserved()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1213–1224 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self) -> "BGE3Embedder":
```

Context manager giris.

Returns:
    BGE3Embedder: self.

Kullanim:
    with BGE3Embedder() as embedder:
        vecs = embedder.encode_documents(texts)
    # unload() otomatik cagrilir

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1226–1237 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __exit__(self, exc_type, exc_val, exc_tb) -> None:
```

Context manager cikis; kaynaklari temizle.

Side Effects:
    unload() cagrilarak model bellekten kaldirilir.
    Exception varsa loglanir ama unload() cagrilmaya devam eder.

**Calls:** `unload()`, `error()`, `str()`, `getLogger()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3Embedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1239–1269 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self):
```

Modeli bellekten kaldir ve cache'i temizle (VRAM temizligi).

Side Effects:
    - Model ve tokenizer bellekten kaldirilir.
    - GPU cache temizlenir.
    - Embedding cache temizlenir (bellek iadesi icin).

**Calls:** `clear()`, `get_stats()`, `force_gc()`, `info()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


## Class: `BGE3MultiVectorEmbedder`

BGE-M3-Legal FlagEmbedding tabanlı çoklu vektör üretici.

Tek encode() çağrısıyla dense + colbert vektörleri üretir.
sparse çıktı TSDAE fine-tuning nedeniyle üretilemez — 
BM25 PostgreSQL tarafında halledilir.

Kullanım:
    embedder = BGE3MultiVectorEmbedder()
    output = embedder.encode_all(["metin1", "metin2"])
    # output = {
    #     "dense": np.ndarray [N, 1024],
    #     "colbert": list[np.ndarray]  # Her biri [T_i, 1024]
    # }

Args:
    model_path: Model yolu. None ise BGE-M3-Lega

**Methods:** 8

### `BGE3MultiVectorEmbedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1305–1330 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `info()`, `get_config()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder._load_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1332–1352 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `warm_up()`, `_load_model()`, `encode_all()` |

**Signature:**
```python
def _load_model(self):
```

Lazy model yükleme.

**Calls:** `time()`, `info()`, `memory_allocated()`, `BGEM3FlagModel()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder.encode_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1354–1392 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_process_document()`, `encode_documents()`, `encode_queries()`, `encode_single()`, `_colbert_maxsim_rerank()`, `main()`, `main()` |

**Signature:**
```python
def encode_all(
```

Tüm vektör tiplerini tek çağrıda üret.

Args:
    texts: Metin listesi.
    batch_size: Batch boyutu (0 = self._batch_size).

Returns:
    {
        "dense": np.ndarray [N, 1024],
        "colbert": list[np.ndarray]  # Her biri [T_i, 1024]
    }
    Not: sparse TSDAE fine-tuning nedeniyle boş olabilir.

**Calls:** `encode()`, `zeros()`, `_load_model()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1394–1396 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(self, texts: list[str]) -> np.ndarray:
```

Sadece dense vektör (geriye dönük uyumluluk).

**Calls:** `encode_all()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder.encode_queries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1398–1400 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_embedder()` |

**Signature:**
```python
def encode_queries(self, queries: list[str]) -> np.ndarray:
```

Sadece dense vektör (geriye dönük uyumluluk).

**Calls:** `encode_all()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1402–1404 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

Tek metin dense vektör.

**Calls:** `encode_all()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1406–1414 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

Modeli bellekten kaldır.

**Calls:** `collect()`, `info()`, `hasattr()`, `empty_cache()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `BGE3MultiVectorEmbedder.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1416–1425 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict:
```

Sağlık durumu.

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


## Class: `EmbeddingCache`

LRU tabanli embedding cache katmani (DiskCache ortaklasmali).

Ortak davranislar (compute_key, TTL kontrolu, hit/miss,
stats, health) DiskCache[np.ndarray]'ten miras alinir.
Bu sinif sadece Memory LRU + persist backend'ini implemente eder.

Kullanim:
    cache = EmbeddingCache(max_size=10000, ttl_seconds=3600)
    key = cache.compute_key("metin")
    if cache.has(key):
        vec = cache.get(key)
    else:
        vec = model.encode(...)
        cache.put(key, vec)

Args:
    max_size: Maksimum

**Methods:** 18

### `EmbeddingCache.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 87–108 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `super()`, `_load_from_disk()`, `exists()`, `_estimate_memory_mb()`, `OrderedDict()`, `info()`, `__init__()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.put()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 110–132 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `process_stream()`, `_store()`, `put_batch()`, `cpu_producer()`, `gpu_worker()`, `test_embedding_cache_put_and_get_vector()`, `test_embedding_cache_returns_copy_not_reference()`, `test_embedding_cache_lru_eviction()` |

**Signature:**
```python
def put(self, key: str, vector: np.ndarray) -> None:
```

Cache'e vektor ekle; LRU eviction uygula.

Args:
    key: compute_key() ile uretilmis hash string.
    vector: (1024,) boyutlu np.float32 vektor.

Side Effects:
    - Cache doluysa en eski entry silinir (LRU).
    - Key zaten varsa guncellenir.

**Calls:** `popitem()`, `EmbeddingCacheEntry()`, `move_to_end()`, `time()`, `len()`, `debug()`, `copy()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._store()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 138–148 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_concrete_cache_put_and_get()`, `test_concrete_cache_has_existing_key()`, `test_concrete_cache_clear_resets_all()`, `test_concrete_cache_ttl_expires_entry()` |

**Signature:**
```python
def _store(self, key: str, value: np.ndarray) -> None:
```

OrderedDict'e kaydet; LRU eviction uygula.

**Calls:** `popitem()`, `EmbeddingCacheEntry()`, `move_to_end()`, `time()`, `len()`, `debug()`, `copy()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 150–154 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self, key: str) -> np.ndarray | None:
```

OrderedDict'ten vektor yukle.

**Calls:** `copy()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 156–157 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `has()` |

**Signature:**
```python
def _exists(self, key: str) -> bool:
```

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._remove()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 159–161 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _remove(self, key: str) -> None:
```

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._clear_all()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 163–166 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `clear()` |

**Signature:**
```python
def _clear_all(self) -> None:
```

**Calls:** `remove()`, `clear()`, `exists()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._touch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 168–173 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get()` |

**Signature:**
```python
def _touch(self, key: str) -> None:
```

LRU guncelle + access metadata.

**Calls:** `time()`, `move_to_end()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._created_at()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 175–178 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()`, `has()` |

**Signature:**
```python
def _created_at(self, key: str) -> float | None:
```

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 180–181 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_stats()`, `test_concrete_cache_clear_resets_all()` |

**Signature:**
```python
def _size(self) -> int:
```

**Calls:** `len()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.get_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 183–209 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_encode_with_cache()` |

**Signature:**
```python
def get_batch(
```

Batch cache lookup.

Args:
    keys: Cache key listesi.

Returns:
    (vectors, miss_indices) tuple'i:
        - vectors: Her key icin vektor veya None.
        - miss_indices: Cache miss olan index'ler.

Performance:
    n=keys uzunlugu icin O(n).

**Calls:** `enumerate()`, `append()`, `get()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.put_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 211–231 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_encode_with_cache()` |

**Signature:**
```python
def put_batch(
```

Batch cache yazma.

Args:
    keys: Cache key listesi.
    vectors: Vektor listesi; keys ile ayni uzunlukta olmalidir.

Raises:
    ValueError: keys ve vectors uzunlugu eslesmiyorsa.

**Calls:** `zip()`, `len()`, `put()`, `ValueError()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.clear()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 233–245 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `clear_cache()`, `clear()`, `clear()`, `extract_legal_references()`, `clear_cache()`, `_clear_all()`, `clear()`, `unload()` |

**Signature:**
```python
def clear(self) -> None:
```

Tum cache'i temizle.

Side Effects:
    Tum entry'ler silinir; istatistikler sifirlanir.
    Disk persistence dosyasi da silinir (varsa).

**Calls:** `remove()`, `clear()`, `info()`, `exists()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._load_from_disk()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 251–296 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `__init__()` |

**Signature:**
```python
def _load_from_disk(self) -> None:
```

Diskten cache'i yukle (SQLite).

Side Effects:
    self._cache doldurulur; mevcut entry'ler korunur.

**Calls:** `execute()`, `close()`, `EmbeddingCacheEntry()`, `exists()`, `time()`, `connect()`, `len()`, `frombuffer()`, `info()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.save_to_disk()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 298–347 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def save_to_disk(self) -> None:
```

Cache'i diske kaydet (SQLite).

Side Effects:
    SQLite dosyasi olusturulur/guncellenir.

Performance:
    O(n) cache boyutuna gore; 10000 entry ~1-2 sn.

**Calls:** `tobytes()`, `execute()`, `close()`, `error()`, `items()`, `connect()`, `len()`, `dirname()`, `astype()`, `makedirs()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.get_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 349–372 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `handle_stats()`, `health()`, `health()`, `health()`, `health()`, `test_qdrant_manager()`, `get_stats()`, `health()` |

**Signature:**
```python
def get_stats(self) -> dict[str, Any]:
```

Cache istatistiklerini dondur.

Returns:
    Dict: size, max_size, hits, misses, hit_ratio, memory_mb,
          ttl_seconds, oldest_entry_age_sec.

**Calls:** `min()`, `values()`, `_estimate_memory_mb()`, `time()`, `len()`, `round()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache._estimate_memory_mb()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 374–378 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `get_stats()` |

**Signature:**
```python
def _estimate_memory_mb(self) -> float:
```

Tahmini bellek kullanimi (MB).

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `EmbeddingCache.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 380–403 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Cache saglik durumunu dondur.

Returns:
    Dict: status (ok/warning/critical), stats, message.

**Calls:** `get_stats()`, `join()`, `append()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


## Class: `EmbeddingCacheEntry`

Tek bir cache girdisini temsil eder.

Args:
    vector: (1024,) boyutlu embedding vektoru (np.float32).
    created_at: Unix timestamp; entry olusturulma zamani.
    access_count: Toplam erisim sayisi (hit tracking icin).
    last_accessed: Son erisimin Unix timestamp'i.

Security:
    vector alani PII icerebilir (metnin embedding temsili);
    disa aktarimda hash key ile birlikte saklanmamalidir.

**Methods:** 0

## Class: `GPUMemoryMonitor`

GPU bellek kullanimini izler ve OOM onleme saglar.

**Methods:** 6

### `GPUMemoryMonitor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 409–413 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, device: int = 0, safety_margin_gb: float = 2.0):
```

**Calls:** `_init_memory()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `GPUMemoryMonitor._init_memory()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 415–423 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()` |

**Signature:**
```python
def _init_memory(self):
```

**Calls:** `is_available()`, `get_device_properties()`, `info()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `GPUMemoryMonitor.get_free_memory()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 425–432 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `can_fit_batch()` |

**Signature:**
```python
def get_free_memory(self) -> int:
```

Kullanilabilir GPU bellegi (bytes)

**Calls:** `is_available()`, `synchronize()`, `get_device_properties()`, `memory_allocated()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `GPUMemoryMonitor.can_fit_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 434–469 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `optimize_batch_size()` |

**Signature:**
```python
def can_fit_batch(
```

Batch'in GPU'ya sigip sigmayacagini tahmin et.

Tahmini hesaplama:
- Model parametreleri: ~3GB (sabit)
- Aktivasyonlar: batch_size * seq_length * hidden_size * layers * bytes
- Guvenlik payi: 2GB

**Calls:** `get_free_memory()`, `warning()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `GPUMemoryMonitor.optimize_batch_size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 471–492 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_safe_encode()` |

**Signature:**
```python
def optimize_batch_size(
```

VRAM durumuna gore optimal batch size belirle.
RTX 5090 32GB: 128'e kadar cikabilir, dusuk VRAM'de otomatik duser.

**Calls:** `is_available()`, `min()`, `can_fit_batch()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


### `GPUMemoryMonitor.force_gc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 494–499 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_safe_encode()`, `unload()` |

**Signature:**
```python
def force_gc(self):
```

GPU bellegini temizle

**Calls:** `is_available()`, `collect()`, `synchronize()`, `empty_cache()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`


## Class: `RapidBGEM3Embedder`

[DEPRECATED] Ileri optimizasyonlu embedder.

Bu sinif BGE3Embedder ile ayni davranisi gosterir; "rapid"
inference icin onnx_exporter.ONNXEmbedder kullanilmalidir.

ONNX Runtime, CPU'da 5-10x daha hizli inference saglar.
Gercek hizli inference icin:

    from onnx_exporter import ONNXEmbedder
    embedder = ONNXEmbedder("./models/bge-m3.onnx")

Bu sinif sadece backward compatibility icin korunmaktadir.
Yeni kodlarda BGE3Embedder veya ONNXEmbedder kullanin.

Args:
    *args: BGE3Embedder argumanla

**Methods:** 1

### `RapidBGEM3Embedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/bge_embedder.py` |
| **Line** | 1456–1465 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, *args, **kwargs):
```

**Calls:** `super()`, `info()`, `__init__()`, `warn()`

**Imports:** `gc`, `logging`, `os`, `threading`, `time`, `warnings`, `collections.OrderedDict`, `dataclasses.dataclass`

