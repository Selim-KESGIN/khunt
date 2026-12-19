# api_analytics.py
**Path:** `/home/gm/_rag_system_pro/api_analytics.py`
**Functions:** 0 | **Classes:** 4
**Chunks:** 20

---

## Imports

- `config.get_config`
- `dataclasses.dataclass`
- `datetime.datetime`
- `datetime.timedelta`
- `logging`
- `metrics.MetricsCollector`
- `os`
- `psutil`
- `psycopg2`
- `psycopg2.sql`
- `random`
- `sys`
- `torch`
- `typing.Any`

## Class: `AnalyticsCollector`

Pipeline analitik veri toplayici.

PostgreSQL ve runtime metriklerinden analitik veriler
uretir. Dashboard grafikleri ve raporlar icin ham veri
saglar.

Kullanim:
    collector = AnalyticsCollector()

    # Zaman serisi
    ts = collector.get_timeseries(hours=24)

    # Arama trendleri
    trends = collector.get_search_trends(limit=10)

    # Cache performans
    cache = collector.get_cache_performance()

    # Dokuman dagilimi
    docs = collector.get_document_distribution()

Args:
    dsn: Pos

**Methods:** 13

### `AnalyticsCollector.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 164–165 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, dsn: str | None = None) -> None:
```

**Calls:** `get_config()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector._get_connection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 167–176 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_record_version()`, `create()`, `get()`, `update()`, `delete()`, `get_versions()`, `get_suggestions()`, `search_advanced()` |

**Signature:**
```python
def _get_connection(self):
```

PostgreSQL baglantisi olustur.

Returns:
    psycopg2 connection objesi.
    
Caller's responsibility: Baglantiyi kapatmak (conn.close() veya context manager).

**Calls:** `connect()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector.get_timeseries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 182–213 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_summary_report()`, `analytics_timeseries()` |

**Signature:**
```python
def get_timeseries(
```

Zaman serisi verilerini uret.

Arama sayisi, ingestion hizi ve cache hit rate icin
zaman serisi verileri dondurur. Gercek veri yoksa
sentetik veri uretir (demo/gelistirme modu).

Args:
    hours: Kac saatlik veri (1-168 = 1-7 gun).
    granularity: Veri粒度: "hour" veya "day".

Returns:
    Dict[str, List[Dict]]: {
        "searches": [{timestamp, value}, ...],
        "ingestion": [{timestamp, value}, ...],
        "cache_hits": [{timestamp, value}, ...],
    }

Performance:
    ~50-100 ms.

**Calls:** `debug()`, `_get_real_timeseries()`, `_get_synthetic_timeseries()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector._get_real_timeseries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 215–282 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `get_timeseries()` |

**Signature:**
```python
def _get_real_timeseries(
```

PostgreSQL'den zaman serisi verisi al.

**Calls:** `execute()`, `close()`, `get()`, `cursor()`, `fetchall()`, `_get_connection()`, `get_summary()`, `MetricsCollector()`, `max()`, `timedelta()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector._get_synthetic_timeseries()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 284–294 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_timeseries()` |

**Signature:**
```python
def _get_synthetic_timeseries(
```

Sentetik zaman serisi verisi uret (demo modu).

**Calls:** `_generate_synthetic_series()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector._generate_synthetic_series()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 296–345 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `_get_real_timeseries()`, `_get_synthetic_timeseries()` |

**Signature:**
```python
def _generate_synthetic_series(
```

Sentetik zaman serisi uret.

Args:
    hours: Kac saatlik veri.
    granularity: "hour" veya "day".
    series_type: "searches", "ingestion", veya "cache".

Returns:
    List[Dict[str, Any]]: Zaman serisi noktalari.

**Calls:** `min()`, `get()`, `append()`, `timedelta()`, `replace()`, `utcnow()`, `isoformat()`, `round()`, `range()`, `random()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector.get_search_trends()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 351–375 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_summary_report()`, `analytics_search_trends()` |

**Signature:**
```python
def get_search_trends(
```

En cok aranan sorgulari getir.

PostgreSQL'den arama loglarini analiz eder. Gercek
veri yoksa sentetik veri dondurur.

Args:
    limit: Maksimum kayit sayisi.
    hours: Son kac saat icindeki aramalar.

Returns:
    List[Dict]: [{query, count, avg_score, last_searched}, ...].

Performance:
    ~30-50 ms.

**Calls:** `_get_real_search_trends()`, `_get_synthetic_search_trends()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector._get_real_search_trends()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 377–411 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_search_trends()` |

**Signature:**
```python
def _get_real_search_trends(
```

Gercek arama trendlerini PostgreSQL'den al.

**Calls:** `execute()`, `close()`, `cursor()`, `fetchall()`, `_get_connection()`, `timedelta()`, `isoformat()`, `utcnow()`, `round()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector._get_synthetic_search_trends()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 413–442 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_search_trends()` |

**Signature:**
```python
def _get_synthetic_search_trends(
```

Sentetik arama trendleri uret (demo modu).

**Calls:** `int()`, `isoformat()`, `timedelta()`, `utcnow()`, `round()`, `random()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector.get_cache_performance()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 448–488 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_summary_report()`, `analytics_cache_perf()` |

**Signature:**
```python
def get_cache_performance(self) -> dict[str, Any]:
```

Cache performans metriklerini getir.

QueryCache ve MetricsCollector'dan cache istatistiklerini
toplar.

Returns:
    Dict: CachePerfMetrics sozlugu.

Performance:
    ~10 ms.

**Calls:** `get()`, `CachePerfMetrics()`, `get_summary()`, `MetricsCollector()`, `to_dict()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector.get_document_distribution()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 494–570 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `get_summary_report()`, `analytics_doc_distribution()` |

**Signature:**
```python
def get_document_distribution(
```

Dokuman dagilim verilerini getir.

PostgreSQL'den dokuman sayilarini ve kategori
dagilimlarini alir.

Returns:
    Dict: {
        "by_type": {"kanun": N, "yonetmelik": M},
        "by_category": [{"kategori": "...", "count": N}, ...],
        "by_year": [{"year": 2023, "count": N}, ...],
    }

Performance:
    ~50-100 ms (3 sorgu).

**Calls:** `execute()`, `fetchone()`, `close()`, `get()`, `cursor()`, `fetchall()`, `_get_connection()`, `Identifier()`, `SQL()`, `items()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector.get_gpu_usage()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 576–632 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `get_summary_report()`, `analytics_gpu_usage()` |

**Signature:**
```python
def get_gpu_usage(self) -> dict[str, Any]:
```

GPU/CPU kullanim metriklerini getir.

torch ve sistem araclari ile GPU/CPU durumunu alir.
GPU yoksa CPU bilgileri dondurur.

Returns:
    Dict: {
        "gpu_available": bool,
        "gpu_count": int,
        "gpu_name": str,
        "gpu_memory_used_mb": int,
        "gpu_memory_total_mb": int,
        "cpu_percent": float,
        "ram_used_mb": int,
        "ram_total_mb": int,
    }

Performance:
    ~20-50 ms.

**Calls:** `virtual_memory()`, `hasattr()`, `memory_allocated()`, `is_available()`, `device_count()`, `get_device_properties()`, `cpu_percent()`, `debug()`, `get_device_name()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


### `AnalyticsCollector.get_summary_report()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 638–662 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `analytics_summary()` |

**Signature:**
```python
def get_summary_report(self) -> dict[str, Any]:
```

Tum analitik verilerini ozet rapor olarak dondur.

Dashboard ilk yuklenmesinde tek istekle tum verileri
almak icin kullanilir.

Returns:
    Dict: {
        "timeseries": {...},
        "search_trends": [...],
        "cache_perf": {...},
        "doc_distribution": {...},
        "gpu_usage": {...},
    }

Performance:
    ~200-300 ms (tum sorgular).

**Calls:** `get_gpu_usage()`, `get_search_trends()`, `get_timeseries()`, `get_document_distribution()`, `get_cache_performance()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


## Class: `CachePerfMetrics`

Cache performans metrikleri.

Attributes:
    hit_rate: Cache hit orani (0-1).
    hits: Toplam hit sayisi.
    misses: Toplam miss sayisi.
    avg_lookup_ms: Ortalama cache lookup suresi (ms).
    size: Cache'teki kayit sayisi.
    ttl_seconds: Varsayilan TTL (saniye).

**Methods:** 1

### `CachePerfMetrics.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 112–121 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Calls:** `round()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


## Class: `SearchTrendItem`

Arama trendi kaydi.

Attributes:
    query: Arama sorgusu.
    count: Aranma sayisi.
    avg_score: Ortalama sonuc skoru.
    last_searched: Son aranma zamani.

**Methods:** 1

### `SearchTrendItem.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 82–89 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Calls:** `round()`

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`


## Class: `TimeSeriesPoint`

Zaman serisi veri noktasi.

Attributes:
    timestamp: ISO 8601 formatinda zaman.
    value: Deger.
    label: Etiket (ornegin "arama_sayisi", "islenen_dokuman").

**Methods:** 1

### `TimeSeriesPoint.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api_analytics.py` |
| **Line** | 61–63 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

JSON-serializable dict'e cevir.

**Imports:** `logging`, `os`, `random`, `sys`, `dataclasses.dataclass`, `datetime.datetime`, `datetime.timedelta`, `typing.Any`

