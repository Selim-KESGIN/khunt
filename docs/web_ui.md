# web_ui.py
**Path:** `/home/gm/_rag_system_pro/web_ui.py`
**Functions:** 3 | **Classes:** 2
**Chunks:** 16

---

## Imports

- `argparse`
- `embedder_factory.EmbedderFactory`
- `gc`
- `gradio`
- `health.SystemHealth`
- `hybrid_search.HybridSearchEngine`
- `json`
- `llm_service.LLMService`
- `logging`
- `qdrant_manager.QdrantManager`
- `sys`
- `time`
- `torch`
- `typing.Any`

## Functions

### `create_gradio_ui()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 489–574 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()` |

**Signature:**
```python
def create_gradio_ui(rag_backend: "RAGBackend") -> Any:
```

Gradio arayuzu olustur.

Args:
    rag_backend: RAGBackend instance (5+1 katmanli pipeline).

Returns:
    gr.Blocks: Gradio arayuzu.

Raises:
    ImportError: Gradio kurulu degilse.

**Calls:** `Dropdown()`, `Blocks()`, `Button()`, `Slider()`, `Markdown()`, `click()`, `Tab()`, `Textbox()`, `Row()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `create_html_fallback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 581–697 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `main()` |

**Signature:**
```python
def create_html_fallback() -> None:
```

Gradio kurulu degilse basit HTML fallback sunar.

Bu fonksiyon Flask/FastAPI gerektirmez; sadece basit bir
HTML dosyasi olusturur ve kullaniciya acmayi onerir.

Side Effects:
    web_ui.html dosyasi olusturulur.

**Calls:** `absolute()`, `Path()`, `write_text()`, `print()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 704–793 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
def main() -> None:
```

Web UI giris noktasi.

Gradio kurulu ise Gradio arayuzunu, degilse HTML fallback'i baslatir.

Kullanim:
    python web_ui.py
    python web_ui.py --port 8080 --host 0.0.0.0

**Calls:** `create_gradio_ui()`, `add_argument()`, `basicConfig()`, `exit()`, `close()`, `RAGBackend()`, `launch()`, `parse_args()`, `print()`, `ArgumentParser()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


## Class: `RAGBackend`

5+1 katmanli tam pipeline: BM25 + Vector + RRF + Rerank + LLM.

HybridSearchEngine (L1-L5) + TurkishLawLM (L6) kullanir:
1. BGE-M3 ile sorgu vektorize edilir
2. PostgreSQL BM25 FTS (4 kaynak: kanun, yonetmelik, yargitay, danistay)
3. Qdrant dense vector arama
4. Relative Score Fusion (BM25 * 0.3 + Vector * 0.7)
5. Cross-Encoder rerank (varsa) veya RRF fallback
6. TurkishLawLM RAG yanit uretimi (citations ile)

Args:
    lazy: True ise ilk aramada GPU'ya model yuklenir (default: True).

Kullanim:

**Methods:** 6

### `RAGBackend.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 253–257 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, lazy: bool = True) -> None:
```

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `RAGBackend._init()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 259–304 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `search()`, `search_rag()`, `main()` |

**Signature:**
```python
def _init(self) -> bool:
```

Backend'i baslat: Embedder + HybridSearchEngine + TurkishLawLM.

BGE-M3 GPU'ya half precision ile yuklenir (~1.2 GB VRAM).
TurkishLawLM ~21 GB VRAM kullanir.
Iki model sirali yuklenir, ayni anda yuklenirse OOM riski vardir.

Returns:
    bool: Basarili ise True.

Raises:
    Yok - tum hatalar yakalanir, False dondurulur.

**Calls:** `type()`, `info()`, `QdrantManager()`, `error()`, `create()`, `connect()`, `LLMService()`, `RuntimeError()`, `HybridSearchEngine()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `RAGBackend.search_rag()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 306–433 |
| **Type** | method |
| **Complexity** | 14 ⚠️ |

**Signature:**
```python
def search_rag(
```

Tam pipeline arama + LLM RAG yanıtı uret.

Is akisi:
1. HybridSearchEngine.search() → BM25 + Vector + RRF + Rerank
2. Sonuclar formatlanir
3. TurkishLawLM.generate_rag() → citations ile LLM yanıtı

Args:
    query: Hukuki sorgu metni.
    doc_type: "hepsi", "kanun", "yonetmelik", "yargitay", "danistay".
    top_k: Donulecek kaynak sayisi.

Returns:
    Tuple: (formatli_kaynak_metni, llm_yanit_metni).
        llm_yanit_metni bos ise LLM basarisiz olmustur.

Side Effects:
    - Lazy modda ilk cagr

**Calls:** `type()`, `str()`, `join()`, `perf_counter()`, `error()`, `max()`, `generate_rag()`, `replace()`, `float()`, `len()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `RAGBackend.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 435–447 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> str:
```

Sistem sagligini kontrol et.

Returns:
    str: JSON formatinda saglik raporu.

**Calls:** `dumps()`, `type()`, `SystemHealth()`, `check_all()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `RAGBackend.qdrant_stats()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 449–463 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def qdrant_stats(self) -> str:
```

Qdrant koleksiyon istatistiklerini dondur.

Returns:
    str: Vektor sayisi ve koleksiyon durumu.

**Calls:** `hasattr()`, `get_collection()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `RAGBackend.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 465–482 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

GPU bellegini temizle, baglantilari kapat.

Side Effects:
    - Engine, embedder ve LLM GPU'dan kaldirilir.
    - Qdrant baglantisi kapatilir.

**Calls:** `collect()`, `info()`, `close()`, `empty_cache()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


## Class: `SearchBackend`

Web UI icin arama backend'i.

Bu sinif HybridSearchEngine'i sarar ve web arayuzu icin
uygun formatta sonuc dondurur.

ONNX Runtime ile hizli CPU inference destegi vardir.
Config'de ONNX_ENABLED=true ise otomatik ONNX kullanilir.

Args:
    lazy: True ise ilk aramada baslatilir (varsayilan: True).
    use_onnx: True/False/None (auto). None ise config'den okunur.
    onnx_path: ONNX model dosya yolu (opsiyonel).

Kullanim:
    # Otomatik secim (config'e gore)
    backend = SearchBackend()

    # Z

**Methods:** 5

### `SearchBackend.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 59–71 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `SearchBackend._init()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 73–116 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `search()`, `search_rag()`, `main()` |

**Signature:**
```python
def _init(self) -> bool:
```

Backend'i baslat.

Returns:
    True: Basarili.
    False: Basarisiz.

Side Effects:
    Embedder, QdrantManager ve HybridSearchEngine olusturulur.

**Calls:** `type()`, `info()`, `QdrantManager()`, `error()`, `create()`, `connect()`, `HybridSearchEngine()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `SearchBackend.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 118–194 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(
```

Arama yap ve sonuclari formatla.

Args:
    query: Arama sorgusu.
    doc_type: "hepsi", "kanun", "yonetmelik".
    top_k: Donulecek sonuc sayisi.

Returns:
    Tuple: (formatli_sonuclar, llm_context).

Side Effects:
    Lazy modda ilk cagrida backend baslatilir.

**Calls:** `type()`, `str()`, `join()`, `error()`, `_init()`, `len()`, `search()`, `enumerate()`, `append()`, `format_for_llm()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `SearchBackend.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 196–208 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> str:
```

Sistem sagligini kontrol et.

Returns:
    str: JSON formatinda saglik raporu.

**Calls:** `dumps()`, `type()`, `SystemHealth()`, `check_all()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`


### `SearchBackend.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/web_ui.py` |
| **Line** | 210–223 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

Kaynaklari temizle.

Side Effects:
    Engine, embedder ve Qdrant baglantilari kapatilir.

**Calls:** `unload()`, `info()`, `close()`, `disconnect()`

**Imports:** `argparse`, `json`, `logging`, `sys`, `typing.Any`, `gradio`, `gc`, `torch`

