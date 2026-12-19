# onnx_exporter.py
**Path:** `/home/gm/_rag_system_pro/onnx_exporter.py`
**Functions:** 2 | **Classes:** 1
**Chunks:** 12

---

## Imports

- `argparse`
- `interfaces.EmbedderInterface`
- `logging`
- `numpy`
- `onnx`
- `onnxruntime`
- `os`
- `pathlib.Path`
- `time`
- `torch`
- `transformers.AutoModel`
- `transformers.AutoTokenizer`
- `typing.Any`

## Functions

### `export_bge_onnx()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 40–160 |
| **Type** | function |
| **Complexity** | 5  |
| **Called by** | `handle_export_onnx()`, `_ensure_onnx_model()`, `main()` |

**Signature:**
```python
def export_bge_onnx(
```

BGE-M3 modelini ONNX formatina export et.

Bu fonksiyon tek seferlik calistirilir. Export edilen .onnx dosyasi
sonraki calistirmalarda ONNXEmbedder ile kullanilir.

Args:
    model_path: HuggingFace model adi veya local yol.
                Ornegin: "BAAI/bge-m3"
    output_path: Cikis ONNX dosya yolu.
                 Ornegin: "./models/bge-m3.onnx"
    max_seq_length: Maksimum sequence uzunlugu; varsayilan 512.
                    Daha uzun metinler icin 8192'e cikilabilir

**Calls:** `mkdir()`, `str()`, `type()`, `info()`, `exists()`, `from_pretrained()`, `error()`, `time()`, `tokenizer()`, `export()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 419–461 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def main() -> None:
```

ONNX export CLI.

Kullanim:
    python onnx_exporter.py BAAI/bge-m3 ./models/bge-m3.onnx
    python onnx_exporter.py BAAI/bge-m3 ./models/bge-m3.onnx --max-seq-length 8192

**Calls:** `basicConfig()`, `add_argument()`, `exit()`, `print()`, `parse_args()`, `export_bge_onnx()`, `ArgumentParser()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


## Class: `ONNXEmbedder`

ONNX Runtime tabanli BGE-M3 embedder.

Export edilmis ONNX modeli kullanarak CPU'da hizli embedding
uretir. Gercek BGE3Embedder'a gore CPU'da 5-10x daha hizlidir.

Args:
    onnx_path: ONNX model dosya yolu.
    tokenizer_path: Tokenizer model yolu (varsayilan: "BAAI/bge-m3").
    max_seq_length: Maksimum sequence uzunlugu; varsayilan 512.
    normalize: Vektorleri normalize et; varsayilan True.

Performance:
    - CPU: ~50-200ms/batch (ONNX Runtime optimizasyonu ile)
    - Bellek: ~2GB (modele

**Methods:** 9

### `ONNXEmbedder.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 197–214 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `_load()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 216–267 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self) -> None:
```

ONNX model ve tokenizer yukle.

Side Effects:
    _session ve _tokenizer baslatilir.

Raises:
    RuntimeError: Model yuklenemezse.

**Calls:** `SessionOptions()`, `get_outputs()`, `int()`, `from_pretrained()`, `InferenceSession()`, `getenv()`, `RuntimeError()`, `info()`, `get_inputs()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder.encode_documents()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 269–296 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `encode_queries()`, `encode_single()`, `encode_queries()`, `_process_document()`, `_flush_gpu_batch()`, `run()`, `test_step2_embedding()`, `main()` |

**Signature:**
```python
def encode_documents(self, texts: list[str]) -> np.ndarray:
```

Dokumanlari embedding'e cevir (ONNX Runtime).

Args:
    texts: Dokuman metinleri listesi.

Returns:
    (N, 1024) boyutlu normalize edilmis embedding matrisi.

Raises:
    RuntimeError: ONNX session baslatilmamissa.

**Calls:** `_encode_single()`, `append()`, `where()`, `RuntimeError()`, `norm()`, `vstack()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder.encode_queries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 298–313 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_embedder()` |

**Signature:**
```python
def encode_queries(self, queries: list[str]) -> np.ndarray:
```

Sorgulari embedding'e cevir.

ONNXEmbedder'da instruction prepending tokenizer seviyesinde
yapilmaz; query ve document embedding ayni sekilde uretilir.
Instruction gerekiyorsa sorgu metnine manuel eklenmelidir.

Args:
    queries: Sorgu metinleri listesi.

Returns:
    (N, 1024) boyutlu embedding matrisi.

**Calls:** `encode_documents()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder.encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 315–327 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `encode_documents()`, `health()`, `test_step4_search()`, `main()`, `_execute_single_subquery()`, `test_encode_single_returns_1024_dim_vector()`, `test_deterministic_counter()` |

**Signature:**
```python
def encode_single(self, text: str, is_query: bool = False) -> np.ndarray:
```

Tek metin embedding.

Args:
    text: Metin.
    is_query: True ise query instruction ekle.

Returns:
    (1024,) boyutlu vektor.

**Calls:** `_encode_single()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder._encode_single()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 329–364 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_documents()`, `encode_single()` |

**Signature:**
```python
def _encode_single(self, text: str) -> np.ndarray:
```

Tek metin icin ONNX inference.

Args:
    text: Metin.

Returns:
    (1024,) boyutlu vektor (normalize edilmemis).

**Calls:** `expand_dims()`, `run()`, `sum()`, `_tokenizer()`, `astype()`, `clip()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder.get_memory_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 366–382 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `health()`, `test_embedder()`, `health()` |

**Signature:**
```python
def get_memory_stats(self) -> dict[str, Any]:
```

Bellek istatistikleri.

Returns:
    Dict: device, model_loaded, ort_provider (CPU/GPU).

**Calls:** `get_providers()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder.unload()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 384–392 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `_close_components()`, `close()`, `handle_search()`, `close()`, `test_step5_cleanup()`, `__exit__()`, `test_embedder()` |

**Signature:**
```python
def unload(self) -> None:
```

ONNX session'i kapat.

Side Effects:
    _session None yapilir; bellek iadesi icin.

**Calls:** `info()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`


### `ONNXEmbedder.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/onnx_exporter.py` |
| **Line** | 394–412 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Saglik durumunu dondur.

Returns:
    Dict: status, component, message.

**Calls:** `get_providers()`

**Imports:** `logging`, `os`, `time`, `pathlib.Path`, `typing.Any`, `numpy`, `interfaces.EmbedderInterface`, `argparse`

