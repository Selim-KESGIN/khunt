# embedder_factory.py
**Path:** `/home/gm/_rag_system_pro/embedder_factory.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 17

---

## Imports

- `api_embedder.APIEmbedder`
- `bge_embedder.BGE3Embedder`
- `bge_embedder.BGE3MultiVectorEmbedder`
- `bge_embedder.MockEmbedder`
- `config.AppConfig`
- `config.get_config`
- `interfaces.EmbedderInterface`
- `logging`
- `numpy`
- `onnx_exporter.ONNXEmbedder`
- `onnx_exporter.export_bge_onnx`
- `os`
- `pathlib.Path`
- `sentence_transformers.SentenceTransformer`
- `threading`
- `torch`

## Class: `EmbedderFactory`

Embedder olusturma fabrikasi (Strategy Pattern).

Uygulama genelinde tek bir noktadan embedder yonetimi saglar.
Config'deki ONNX_ENABLED degerine veya parametrelere gore
otomatik olarak en uygun embedder'i olusturur.

Oncelik Sirasi:
    1. ONNX Runtime (hizli CPU inference)
    2. BGE3Embedder (GPU/CPU standard)
    3. MockEmbedder (test/is gelistirme)

Fallback Davranisi:
    ONNX basarisiz olursa (model yok, onnxruntime kurulu degil,
    vb.) otomatik olarak BGE3Embedder'a gecis yapilir.

**Methods:** 9

### `EmbedderFactory._cache_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 148–172 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_suggestions()`, `create()` |

**Signature:**
```python
def _cache_key(
```

Cache anahtari olustur.

Ayni parametrelerle create() cagrildiginda ayni
instance dondurulur. Key format: pipe-ayrimli string.

Args:
    model_name: Model ismi ("bge-m3", "e5-multilingual").
    use_onnx: ONNX kullanim flag'i.
    onnx_path: ONNX model dosya yolu.

Returns:
    str: Cache anahtari.

Example:
    "bge-m3|onnx|/models/bge-m3.onnx"
    "e5-multilingual|torch|none"

**Calls:** `str()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory.clear_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 175–189 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `close()` |

**Signature:**
```python
def clear_cache() -> None:
```

Tum cached instance'lari temizle.

Kullanim:
    # GPU bellegini tamamen temizlemek icin
    EmbedderFactory.clear_cache()
    torch.cuda.empty_cache()

Side Effects:
    _cache dict temizlenir; mevcut instance'lar
    garbage collected olur (referans kalmazsa).

**Calls:** `clear()`, `info()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory.create()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 192–279 |
| **Type** | method |
| **Complexity** | 14 ⚠️ |
| **Called by** | `batch_create()`, `_init()`, `_init()`, `handle_ingest()`, `handle_search()`, `encode_documents()`, `__init__()`, `_get_embedder()` |

**Signature:**
```python
def create(
```

Uygun embedder'i olustur.

Config'e (ONNX_ENABLED) veya parametrelere gore en uygun
embedder'i olusturur.

Args:
    use_onnx: True/False/None (auto).
    onnx_path: ONNX model dosya yolu.
    fallback: ONNX başarısız olursa BGE3Embedder'a geçiş.
    model_name: "bge-m3" veya "e5-multilingual".
    use_multivector: True ise FlagEmbedding tabanlı 
        BGE3MultiVectorEmbedder (dense + colbert).
        Faz 1+ için, varsayılan False.

Returns:
    EmbedderInterface: Seçili embedder instance.

**Calls:** `_try_onnx()`, `get()`, `BGE3Embedder()`, `get_config()`, `_fallback_chain()`, `keys()`, `list()`, `_create_sentence_transformer()`, `getenv()`, `lower()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory._create_sentence_transformer()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 282–308 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `create()`, `_fallback_chain()` |

**Signature:**
```python
def _create_sentence_transformer(model_path: str) -> EmbedderInterface:
```

Sentence-transformers tabanli embedder olustur.

E5-multilingual gibi alternatif modeller icin.
SentenceTransformer dogrudan kullanilir; BGE3Embedder'dan
farkli olarak OOM korumasi ve GPU memory monitor icermez.

Args:
    model_path: HuggingFace model ismi ("intfloat/multilingual-e5-large").

Returns:
    EmbedderInterface: SentenceTransformerEmbedder instance.

Raises:
    RuntimeError: Model yuklenemezse.

**Calls:** `RuntimeError()`, `info()`, `SentenceTransformerEmbedder()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory._try_onnx()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 311–359 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `create()` |

**Signature:**
```python
def _try_onnx(
```

ONNX embedder olusturmayi dene; basarisiz olursa None don.

Private metod; disaridan cagrilmamalidir.
FAZ 2.10: Artik dogrudan BGE3Embedder'a fallback yapmaz;
basarisizlikta None donerek _fallback_chain'e birakir.

Args:
    cfg: Uygulama konfigurasyonu.
    onnx_path: Kullanici tarafindan verilen ONNX model yolu.
    fallback: True ise basarisizlikta None doner (chain devreye girer).

Returns:
    EmbedderInterface veya None (basarisizsa).

Raises:
    RuntimeError: fallback=False ise.

**Calls:** `type()`, `_ensure_onnx_model()`, `exists()`, `ONNXEmbedder()`, `RuntimeError()`, `info()`, `Path()`, `warning()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory._fallback_chain()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 362–436 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `create()` |

**Signature:**
```python
def _fallback_chain(
```

FAZ 2.10: Zincirleme model fallback - model redundancy.

BGE-M3 primary model basarisiz oldugunda sirayla dener:
1. ONNX Runtime (eger torch degilse)
2. BGE3Embedder (torch FP16/CPU)
3. E5-small (hafif CPU-friendly, 384 dim)
4. API-embedding (OpenAI/Anthropic - son çare)

Her adimda loglanir; hangi modelin devreye girdigi bilinir.

Args:
    cfg: Uygulama konfigurasyonu.
    onnx_path: ONNX model yolu.
    preferred_onnx: True ise once ONNX dene.

Returns:
    EmbedderInterface: Basarili olan il

**Calls:** `type()`, `str()`, `join()`, `BGE3Embedder()`, `exists()`, `append()`, `ONNXEmbedder()`, `_create_sentence_transformer()`, `_create_api_embedder()`, `RuntimeError()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory._create_api_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 439–475 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_fallback_chain()` |

**Signature:**
```python
def _create_api_embedder(cfg: AppConfig) -> EmbedderInterface:
```

FAZ 2.10: API-bazli embedding saglayici olustur.

OpenAI, Anthropic veya diger API-bazli embedding servislerini
kullanir. Son çare (tertiary fallback) olarak kullanilir;
maliyetli oldugundan loglanir ve monitor edilir.

Args:
    cfg: Uygulama konfigurasyonu (api_key, model_name).

Returns:
    EmbedderInterface: APIEmbedder instance.

Raises:
    RuntimeError: API key yoksa veya servis ulasilamazsa.

**Calls:** `RuntimeError()`, `info()`, `getenv()`, `APIEmbedder()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory._ensure_onnx_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 478–529 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_try_onnx()` |

**Signature:**
```python
def _ensure_onnx_model(cfg: AppConfig, model_path: str) -> str:
```

ONNX modeli yoksa otomatik export et.

Model dosyasinin varligini kontrol eder; yoksa
HuggingFace BGE-M3'u ONNX formatina cevirir.
Bu islem tek seferliktir; sonraki calistirmalarda
export edilmis model kullanilir.

Args:
    cfg: Uygulama konfigurasyonu (tokenizer_path, max_seq_length).
    model_path: Hedef ONNX model dosya yolu.

Returns:
    str: ONNX model dosya yolu (export sonrasi).

Raises:
    RuntimeError: Export basarisiz olursa.

Side Effects:
    - model_path dizini yoksa olusturulur

**Calls:** `mkdir()`, `export_bge_onnx()`, `RuntimeError()`, `info()`, `Path()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `EmbedderFactory.create_mock()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 532–547 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def create_mock() -> EmbedderInterface:
```

Test/is gelistirme icin mock embedder olustur.

Gercek model yuklemeden test yapmak icin kullanilir.
Uretilen vektorler rastgeledir; production'da kullanilmamalidir.

Returns:
    EmbedderInterface: MockEmbedder instance.

Example:
    >>> embedder = EmbedderFactory.create_mock()
    >>> vectors = embedder.encode_documents(["test"])

**Calls:** `MockEmbedder()`, `info()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


## Class: `SentenceTransformerEmbedder`

sentence-transformers tabanli embedder (E5-multilingual).

BGE3Embedder'dan farkli olarak basit bir wrapper'tir;
OOM korumasi ve GPU memory monitor icermez.

Args:
    model_name: HuggingFace model ismi.
    device: "cuda", "cpu", veya "auto".

Raises:
    ImportError: sentence-transformers kurulu degilse.

**Methods:** 6

### `SentenceTransformerEmbedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 60–64 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, model_name: str, device: str = "auto") -> None:
```

**Calls:** `info()`, `SentenceTransformer()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `SentenceTransformerEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 66–70 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(
```

**Calls:** `encode()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `SentenceTransformerEmbedder.encode_queries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 72–76 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_embedder()` |

**Signature:**
```python
def encode_queries(
```

**Calls:** `encode()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `SentenceTransformerEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 78–80 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

**Calls:** `encode()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `SentenceTransformerEmbedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 82–85 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

**Calls:** `empty_cache()`

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`


### `SentenceTransformerEmbedder.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/embedder_factory.py` |
| **Line** | 87–88 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict:
```

**Imports:** `logging`, `os`, `threading`, `pathlib.Path`, `numpy`, `config.AppConfig`, `config.get_config`, `interfaces.EmbedderInterface`

