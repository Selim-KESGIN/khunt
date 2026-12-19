# test_api_live.py
**Path:** `/home/gm/_rag_system_pro/tests/test_api_live.py`
**Functions:** 39 | **Classes:** 0
**Chunks:** 39

---

## Imports

- `json`
- `time`
- `urllib.error`
- `urllib.request`

## Functions

### `_req()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 20–32 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `test_health_ok()`, `test_health_response_time()`, `test_root_ok()`, `test_metrics_ok()`, `test_stats_ok()`, `test_search_basic()`, `test_search_with_doc_types()`, `test_search_elapsed_time()` |

**Signature:**
```python
def _req(method: str, path: str, body: dict | None = None, timeout: int = 60) -> tuple[int, dict]:
```

HTTP istegi yap, (status_code, json_body) dondur.

**Calls:** `Request()`, `loads()`, `read()`, `str()`, `encode()`, `add_header()`, `dumps()`, `urlopen()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_health_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 39–45 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_ok():
```

Saglik kontrolu basarili.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_health_response_time()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 48–54 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_health_response_time():
```

Health 1s altinda donmeli.

**Calls:** `time()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_root_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 57–61 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_root_ok():
```

Kok endpoint.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_metrics_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 68–74 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_metrics_ok():
```

Pipeline metrikleri.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_metrics_prometheus()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 77–83 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_metrics_prometheus():
```

Prometheus scraping endpoint.

**Calls:** `Request()`, `read()`, `decode()`, `len()`, `urlopen()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_stats_ok()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 86–91 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_stats_ok():
```

Kisa istatistikler.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_basic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 98–106 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_basic():
```

Temel arama.

**Calls:** `len()`, `get()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_with_doc_types()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 109–115 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_with_doc_types():
```

Dokuman tipi filtresiyle arama.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_elapsed_time()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 118–124 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_elapsed_time():
```

Arama suresi olculmeli.

**Calls:** `get()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_empty_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 127–132 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_empty_query():
```

Bos sorgu reddedilmeli.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_sources_list()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 139–144 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_sources_list():
```

Arama kaynaklari listelenebilmeli.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 147–152 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_suggestions():
```

Arama onerileri.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_rag_basic()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 159–167 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_basic():
```

Temel RAG sorgusu.

**Calls:** `len()`, `get()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_rag_with_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 170–176 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_with_sources():
```

RAG cevabi kaynak icermeli.

**Calls:** `len()`, `get()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_rag_chat()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 179–186 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_chat():
```

Multi-turn RAG chat.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_rag_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 189–203 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_stream():
```

Streaming RAG SSE.

**Calls:** `Request()`, `read()`, `get()`, `encode()`, `add_header()`, `len()`, `dumps()`, `urlopen()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_list()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 210–216 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_list():
```

Dokuman listesi.

**Calls:** `len()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_pagination()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 219–228 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_pagination():
```

Sayfalama calisiyor.

**Calls:** `len()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_filter_by_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 231–236 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_documents_filter_by_type():
```

doc_type filtresi.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 239–243 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_search():
```

Ad ile arama.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 246–254 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_documents_suggestions():
```

Autocomplete onerileri.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_document_get_by_id()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 257–264 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_document_get_by_id():
```

ID ile dokuman getir.

**Calls:** `get()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_document_not_found()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 267–270 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_document_not_found():
```

Var olmayan dokuman 404 donmeli.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_document_create_and_delete()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 273–289 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_document_create_and_delete():
```

Dokuman olustur ve sil.

**Calls:** `get()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_analytics_summary()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 296–300 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_analytics_summary():
```

Analytics ozet raporu.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_analytics_search_trends()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 303–306 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_analytics_search_trends():
```

Arama trendleri.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_analytics_cache_perf()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 309–312 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_analytics_cache_perf():
```

Cache performans metrikleri.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_analytics_doc_distribution()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 315–318 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_analytics_doc_distribution():
```

Dokuman dagilimi.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_analytics_gpu_usage()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 321–324 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_analytics_gpu_usage():
```

GPU/CPU kullanimi.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_ingest_status()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 331–338 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_ingest_status():
```

Ingestion durumu.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_feedback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 345–352 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_feedback():
```

Geri bildirim kaydetme.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_feedback_negative()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 355–362 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_feedback_negative():
```

Negatif geri bildirim.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_api_v1_root()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 369–372 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_api_v1_root():
```

API v1 kok.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_search_invalid_json()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 379–388 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_search_invalid_json():
```

Gecersiz JSON 422 donmeli.

**Calls:** `Request()`, `add_header()`, `urlopen()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_invalid_page()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 391–394 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_invalid_page():
```

Gecersiz sayfa numarasi 422 donmeli.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_documents_invalid_page_size()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 397–400 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_documents_invalid_page_size():
```

Gecersiz sayfa boyutu 422 donmeli.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_rag_empty_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 403–408 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_empty_query():
```

Bos RAG sorgusu reddedilmeli.

**Calls:** `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`


### `test_response_times()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_live.py` |
| **Line** | 415–428 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_response_times():
```

Kritik endpoint'ler kabul edilebilir surede donmeli.

**Calls:** `time()`, `items()`, `_req()`

**Imports:** `json`, `time`, `urllib.error`, `urllib.request`, `urllib.request`

