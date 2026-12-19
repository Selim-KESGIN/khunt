# system.py
**Path:** `/home/gm/_rag_system_pro/api/routes/system.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `api.api_dependencies.*`
- `api.api_exceptions.*`
- `api.api_models.*`
- `fastapi.APIRouter`
- `fastapi.Depends`
- `fastapi.responses.PlainTextResponse`
- `logging`
- `reflex_ui.backend.RAGBackend`
- `time`

## Functions

### `health_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/system.py` |
| **Line** | 23–62 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
async def health_endpoint() -> HealthResponse:
```

Sistem saglik kontrolu.

Tum bilesenlerin (PostgreSQL, Qdrant, GPU, ONNX, Config)
saglik durumunu dondurur.

Returns:
    HealthResponse: Saglik raporu.

Performance:
    ~1-3 sn; baglanti testleri icerir.

**Calls:** `str()`, `get()`, `RAGBackend()`, `error()`, `HealthResponse()`, `check_health()`, `items()`, `HealthComponent()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Depends`, `fastapi.responses.PlainTextResponse`


### `metrics_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/system.py` |
| **Line** | 75–123 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
async def metrics_endpoint() -> MetricsResponse:
```

Pipeline metriklerini getir.

Returns:
    MetricsResponse: Performans istatistikleri.

**Calls:** `str()`, `get()`, `RAGBackend()`, `get_metrics()`, `error()`, `int()`, `time()`, `MetricsResponse()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Depends`, `fastapi.responses.PlainTextResponse`


### `metrics_prometheus_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/system.py` |
| **Line** | 136–163 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def metrics_prometheus_endpoint(
```

Prometheus scraping endpoint'i.

Returns:
    PlainTextResponse: Prometheus formatinda metrikler.

Format:
    # HELP rag_pipeline_docs_processed_total Toplam islenen dokuman
    # TYPE rag_pipeline_docs_processed_total counter
    rag_pipeline_docs_processed_total 1500
    # ve diger metrikler...

Scraping:
    Prometheus config:
        scrape_configs:
          - job_name: 'rag-pipeline'
            static_configs:
              - targets: ['localhost:8000']
            metrics_path: '/api/v1

**Calls:** `Depends()`, `get()`, `format_prometheus()`, `PlainTextResponse()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Depends`, `fastapi.responses.PlainTextResponse`


### `stats_endpoint()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/system.py` |
| **Line** | 172–201 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def stats_endpoint() -> BaseResponse:
```

Kisa ozet istatistikler.

Returns:
    BaseResponse: Dokuman sayilari ve uptime.

**Calls:** `str()`, `BaseResponse()`, `get()`, `RAGBackend()`, `int()`, `time()`, `get_document_count()`

**Imports:** `logging`, `time`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Depends`, `fastapi.responses.PlainTextResponse`

