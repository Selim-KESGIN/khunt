# analytics.py
**Path:** `/home/gm/_rag_system_pro/api/routes/analytics.py`
**Functions:** 6 | **Classes:** 0
**Chunks:** 6

---

## Imports

- `api.api_dependencies.*`
- `api.api_exceptions.*`
- `api.api_models.*`
- `api_analytics.AnalyticsCollector`
- `fastapi.APIRouter`
- `fastapi.Query`
- `logging`

## Functions

### `analytics_timeseries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/analytics.py` |
| **Line** | 18–54 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def analytics_timeseries(
```

Zaman serisi verilerini getir.

Arama sayisi, ingestion hizi ve cache hit rate icin
zaman serisi verileri dondurur.

Args:
    hours: Kac saatlik veri (1-168).
    granularity: "hour" veya "day".

Returns:
    BaseResponse: {
        "searches": [{timestamp, value}, ...],
        "ingestion": [{timestamp, value}, ...],
        "cache_hits": [{timestamp, value}, ...],
    }

**Calls:** `str()`, `BaseResponse()`, `get()`, `error()`, `get_timeseries()`, `AnalyticsCollector()`, `Query()`

**Imports:** `logging`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Query`, `api_analytics.AnalyticsCollector`, `api_analytics.AnalyticsCollector`


### `analytics_search_trends()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/analytics.py` |
| **Line** | 63–92 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def analytics_search_trends(
```

En cok aranan sorgulari getir.

Args:
    limit: Maksimum kayit sayisi.
    hours: Son kac saat icindeki aramalar.

Returns:
    BaseResponse: [{query, count, avg_score, last_searched}, ...].

**Calls:** `str()`, `BaseResponse()`, `get()`, `get_search_trends()`, `error()`, `AnalyticsCollector()`, `len()`, `Query()`

**Imports:** `logging`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Query`, `api_analytics.AnalyticsCollector`, `api_analytics.AnalyticsCollector`


### `analytics_cache_perf()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/analytics.py` |
| **Line** | 101–123 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def analytics_cache_perf() -> BaseResponse:
```

Cache performans metriklerini getir.

Returns:
    BaseResponse: {hit_rate, hits, misses, avg_lookup_ms, size, ttl_seconds}.

**Calls:** `str()`, `BaseResponse()`, `get()`, `error()`, `AnalyticsCollector()`, `get_cache_performance()`

**Imports:** `logging`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Query`, `api_analytics.AnalyticsCollector`, `api_analytics.AnalyticsCollector`


### `analytics_doc_distribution()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/analytics.py` |
| **Line** | 132–158 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def analytics_doc_distribution() -> BaseResponse:
```

Dokuman dagilim verilerini getir.

Returns:
    BaseResponse: {
        "by_type": {"kanun": N, "yonetmelik": M},
        "by_category": [{"kategori": "...", "count": N}, ...],
        "total": N,
    }

**Calls:** `str()`, `BaseResponse()`, `get()`, `error()`, `get_document_distribution()`, `AnalyticsCollector()`

**Imports:** `logging`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Query`, `api_analytics.AnalyticsCollector`, `api_analytics.AnalyticsCollector`


### `analytics_gpu_usage()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/analytics.py` |
| **Line** | 167–191 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def analytics_gpu_usage() -> BaseResponse:
```

GPU ve CPU kullanim metriklerini getir.

Returns:
    BaseResponse: {gpu_available, gpu_count, gpu_name,
        gpu_memory_used_mb, gpu_memory_total_mb,
        cpu_percent, ram_used_mb, ram_total_mb}.

**Calls:** `str()`, `get_gpu_usage()`, `get()`, `BaseResponse()`, `error()`, `AnalyticsCollector()`

**Imports:** `logging`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Query`, `api_analytics.AnalyticsCollector`, `api_analytics.AnalyticsCollector`


### `analytics_summary()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/routes/analytics.py` |
| **Line** | 200–234 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def analytics_summary(
```

Tum analitik verilerini tek istekte getir.

Dashboard ilk yuklenmesinde kullanilir.

Args:
    hours: Kac saatlik veri.

Returns:
    BaseResponse: {timeseries, search_trends, cache_perf,
        doc_distribution, gpu_usage}.

Performance:
    ~200-300 ms.

**Calls:** `str()`, `BaseResponse()`, `get()`, `error()`, `AnalyticsCollector()`, `Query()`, `get_summary_report()`

**Imports:** `logging`, `api.api_dependencies.*`, `api.api_exceptions.*`, `api.api_models.*`, `fastapi.APIRouter`, `fastapi.Query`, `api_analytics.AnalyticsCollector`, `api_analytics.AnalyticsCollector`

