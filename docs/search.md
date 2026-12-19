# search.py
**Path:** `/home/gm/_rag_system_pro/api/routes/search.py`
**Functions:** 12 | **Classes:** 0
**Chunks:** 12

---

## Imports

- `api.api_dependencies.*`
- `api.api_exceptions.*`
- `api.api_models.*`
- `asyncio`
- `evaluation.ragas_evaluator.RagasEvaluator`
- `fastapi.APIRouter`
- `fastapi.BackgroundTasks`
- `fastapi.Depends`
- `fastapi.Query`
- `fastapi.Request`
- `fastapi.responses.StreamingResponse`
- `feedback.storage.FeedbackStorage`
- `hybrid_search.ClarificationNeeded`
- `json`
- `logging`
- `observability.langfuse_tracer.langfuse_tracer`
- `query_expansion.QueryExpansion`
- `rag_chain.RAGChain`
- `reflex_ui.backend.RAGBackend`
- `search_suggestions.SearchSuggestionEngine`
- `time`
- `typing.Any`
- `uuid`

## Functions

### `api_root()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 19–31 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def api_root() -> dict:
```

API v1 kok endpoint'i.

**Calls:** `get()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `search_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 45–145 |
| **Type** | function |
| **Complexity** | 7  |

**Signature:**
```python
async def search_endpoint(
```

Hibrit arama endpoint'i.

Pipeline: BM25 FTS -> Vector Search -> RRF -> Cross-Encoder Rerank

Args:
    request: Arama istegi (query, doc_types, top_k, vb.)
    req: FastAPI Request (rate limiting icin).
    metrics_dep: MetricsCollector dependency (arama metrigi kaydeder).

Returns:
    SearchResponse: Sirali arama sonuclari + LLM context.

Raises:
    HTTPException 429: Rate limit asildi.
    HTTPException 500: Pipeline hatasi.

Performance:
    ~1-3 sn (embedding + vector search + rerank).

S

**Calls:** `post()`, `SearchResultItem()`, `record_search()`, `get()`, `RAGBackend()`, `Depends()`, `str()`, `error()`, `replace()`, `time()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `search_suggestions_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 154–171 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
async def search_suggestions_endpoint(
```

Arama onerileri dondurur.

**Calls:** `get_suggestions()`, `post()`, `str()`, `error()`, `QueryExpansion()`, `check_rate_limit()`, `PipelineError()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `list_search_sources_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 182–229 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def list_search_sources_endpoint(
```

Tanimli arama kaynaklarini listele.

DINAMIK KAYNAK YONETIMI:
search_sources tablosundaki aktif kaynaklari dondurur.
Yeni kaynak eklendiginde otomatik gorunur.

Returns:
    SearchSourcesResponse: Kaynak listesi.

Security:
    connection_url dondurulmez (gizli bilgi).

**Calls:** `list_search_sources()`, `str()`, `get()`, `RAGBackend()`, `error()`, `SearchSourceItem()`, `SearchSourcesResponse()`, `len()`, `check_rate_limit()`, `PipelineError()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `register_source_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 239–308 |
| **Type** | function |
| **Complexity** | 5  |

**Signature:**
```python
async def register_source_endpoint(
```

Yeni arama kaynagi ekle.

DINAMIK KAYNAK YONETIMI:
PostgreSQL tablo, dosya sistemi veya harici API olarak
yeni bir arama kaynagi ekler. Kod degisikligi gerekmez.

Args:
    request: Kaynak konfigurasyonu.

Returns:
    BaseResponse: Ekleme sonucu.

Raises:
    ValidationError: Eksik zorunlu alan.
    PipelineError: Ekleme sirasinda hata.

Side Effects:
    search_sources tablosuna INSERT yapar.
    PostgreSearch cache'i temizlenir.

Ornek:
    {
        "source_name": "İBB Meclis Kararlari",

**Calls:** `post()`, `str()`, `BaseResponse()`, `get()`, `RAGBackend()`, `error()`, `register_search_source()`, `ValidationError()`, `model_dump()`, `dumps()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `reload_sources_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 317–344 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def reload_sources_endpoint(
```

Arama kaynaklarini yeniden yukle.

Yeni kaynak eklendiginde cache'i temizler.

Returns:
    BaseResponse: Islem sonucu.

**Calls:** `post()`, `str()`, `BaseResponse()`, `get()`, `RAGBackend()`, `reload_search_sources()`, `error()`, `check_rate_limit()`, `PipelineError()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `rag_chat_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 361–432 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
async def rag_chat_endpoint(
```

Multi-turn RAG endpoint'i.

Her session_id icin ayri bellek tutar; onceki sorularin
baglamini korur.

Args:
    request: Arama istegi.
    req: FastAPI Request.
    session_id: Sohbet oturum kimligi.

Returns:
    RAGResponse: Yanit + kaynaklar.

**Calls:** `post()`, `str()`, `get()`, `Depends()`, `error()`, `run_multi_turn()`, `add_task()`, `RagasEvaluator()`, `RAGSourceItem()`, `Query()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `rag_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 446–528 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
async def rag_endpoint(
```

RAG endpoint'i: retrieve -> generate.

Pipeline:
    1. Hybrid search ile ilgili chunk'lari bul
    2. LLM'e context + soru gonder
    3. Kaynaklandirilmis yanıt dondur

Args:
    request: Arama istegi (query, doc_types, top_k).
    req: FastAPI Request.

Returns:
    RAGResponse: LLM yanıtı + kullanılan kaynaklar.
        answer: Kaynak atıfları içeren yanıt.
        sources: [{doc_id, section_path, legal_refs, score}].

Raises:
    HTTPException 429: Rate limit asildi.
    HTTPException 500: L

**Calls:** `post()`, `str()`, `run()`, `error()`, `getattr()`, `uuid4()`, `add_task()`, `RagasEvaluator()`, `RAGSourceItem()`, `RAGChain()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `search_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 541–603 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
async def search_suggestions(
```

Gelismis arama onerileri.

uc kaynaktan onerileri birlestirir:
    1. Populer sorgular (search_history)
    2. Hukuki terimler (onceden tanimli)
    3. Dokuman basliklari (PostgreSQL)

Args:
    q: Kismi arama metni (min 2 karakter).
    max_suggestions: Maksimum oneri sayisi (1-20).
    include_meta: True ise kaynak ve skor bilgisi doner.

Returns:
    BaseResponse: {
        "suggestions": ["oneri1", "oneri2", ...],
        "partial": "kismi_metin",
        "count": N,
    }

Performance:

**Calls:** `get_suggestions()`, `str()`, `BaseResponse()`, `get()`, `error()`, `get_suggestions_with_meta()`, `len()`, `Query()`, `strip()`, `SearchSuggestionEngine()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `record_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 612–642 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `search_endpoint()`, `record_search()` |

**Signature:**
```python
async def record_search(
```

Arama sorgusunu populerlik istatistikleri icin kaydet.

Args:
    request: Arama istegi (query alani kullanilir).

Side Effects:
    - search_history.db'ye kayit ekler.

Returns:
    BaseResponse: Kayit sonucu.

**Calls:** `post()`, `str()`, `BaseResponse()`, `record_search()`, `debug()`, `SearchSuggestionEngine()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `rag_stream_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 660–781 |
| **Type** | function |
| **Complexity** | 13 ⚠️ |
| **Called by** | `test_sse_heartbeat_and_timeout()`, `test_stream_metrics_recorded()` |

**Signature:**
```python
async def rag_stream_endpoint(
```

Streaming RAG endpoint'i (SSE).

Pipeline: Hybrid Search → LLM Generate → Stream Chunks

Args:
    request: Arama isteği (query, doc_types, top_k).
    req: FastAPI Request.

Returns:
    StreamingResponse: text/event-stream formatında.

Format:
    data: {"type": "start"}
    data: {"type": "chunk", "content": "ilk parca..."}
    data: {"type": "chunk", "content": "ikinci parca..."}
    data: {"type": "sources", "sources": [...]}
    data: {"type": "done"}

Performance:
    ~2-5 sn toplam; ilk

**Calls:** `get()`, `search()`, `StreamingResponse()`, `append()`, `post()`, `str()`, `error()`, `run_stream()`, `event_generator()`, `RAGChain()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`


### `feedback_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/search.py` |
| **Line** | 790–829 |
| **Type** | function |
| **Complexity** | 6  |

**Signature:**
```python
async def feedback_endpoint(
```

RAG/Arama yanitlarina geri bildirim kaydeder.

**Calls:** `post()`, `str()`, `BaseResponse()`, `error()`, `trace()`, `FeedbackStorage()`, `PipelineError()`, `warning()`, `save_feedback()`, `info()`

**Imports:** `asyncio`, `json`, `logging`, `time`, `uuid`, `typing.Any`, `api.api_dependencies.*`, `api.api_exceptions.*`

