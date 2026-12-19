# metrics.py
**Path:** `/home/gm/_rag_system_pro/metrics.py`
**Functions:** 1 | **Classes:** 3
**Chunks:** 24

---

## Imports

- `dataclasses.dataclass`
- `dataclasses.field`
- `http.server.BaseHTTPRequestHandler`
- `http.server.HTTPServer`
- `logging`
- `threading`
- `time`
- `typing.Any`

## Functions

### `start_http_server()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 425–504 |
| **Type** | function |
| **Complexity** | 4  |

**Signature:**
```python
def start_http_server(
```

Basit HTTP sunucusu baslat (Prometheus scraping icin).

Args:
    collector: MetricsCollector instance.
    port: Dinlenecek port.
    host: Dinlenecek adres.

Side Effects:
    Arka planda HTTP sunucu calistirir (blocking).

Security:
    Bu basit sunucu production ortaminda kullanilmamalidir.
    Gercek deployment'ta Prometheus exporter veya WSGI kullanilir.

**Calls:** `write()`, `send_response()`, `encode()`, `serve_forever()`, `HTTPServer()`, `end_headers()`, `format_prometheus()`, `debug()`, `send_header()`, `info()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


## Class: `Counter`

Artirimli sayac (monotonik).

Args:
    name: Metrik adi (Prometheus).
    help_text: Aciklama metni.
    labels: Opsiyonel label sozlugu.

**Methods:** 2

### `Counter.inc()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 55–64 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `record_doc_processed()`, `record_doc_failed()`, `record_search()`, `record_cache_hit()`, `record_cache_miss()`, `record_route_decision()`, `record_stream_chunk()`, `record_stream_error()` |

**Signature:**
```python
def inc(self, amount: float = 1.0) -> None:
```

Sayaci artir.

Args:
    amount: Artis miktari (varsayilan: 1.0).

Thread-Safety:
    Bu metod thread-safe degil; cagiran taraf senkronize etmeli.

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `Counter.format()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 66–81 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run_stream()`, `run_multi_turn()`, `listen_pg_notify()`, `create()`, `get()`, `update()`, `delete()`, `search_advanced()` |

**Signature:**
```python
def format(self) -> str:
```

Prometheus formatinda metrik satiri.

Returns:
    str: '# HELP ... # TYPE ... metric_name{labels} value' formatinda.

**Calls:** `append()`, `join()`, `items()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


## Class: `Histogram`

Histogram sayac (süre dagilimi).

Goerlendirilmis bucket'lar: 0.005, 0.01, 0.025, 0.05, 0.1,
0.25, 0.5, 1.0, 2.5, 5.0, 10.0 saniye.

Args:
    name: Metrik adi (Prometheus).
    help_text: Aciklama metni.
    buckets: Bucket sinirlari (varsayilan: yukaridaki).

**Methods:** 3

### `Histogram.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 107–109 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __post_init__(self):
```

**Calls:** `fromkeys()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `Histogram.observe()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 111–124 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `record_embedding()`, `record_chunking()`, `record_search()`, `record_route_decision()`, `record_stream_ttfb()` |

**Signature:**
```python
def observe(self, value: float) -> None:
```

Gozlem degeri ekle.

Args:
    value: Gozlemlenen deger (saniye cinsinden sure).

Thread-Safety:
    Bu metod thread-safe degil; cagiran taraf senkronize etmeli.

**Calls:** `get()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `Histogram.format()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 126–141 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run_stream()`, `run_multi_turn()`, `listen_pg_notify()`, `create()`, `get()`, `update()`, `delete()`, `search_advanced()` |

**Signature:**
```python
def format(self) -> str:
```

Prometheus formatinda histogram satirlari.

Returns:
    str: Bucket satirlari + sum + count.

**Calls:** `str()`, `join()`, `get()`, `float()`, `sorted()`, `append()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


## Class: `MetricsCollector`

RAG Pipeline metrik toplayicisi.

Prometheus scraping formatinda metrik uretir.
Thread-safe degildir; single-thread kullanim icin tasarlanmistir.
Multi-thread senaryoda her thread kendi instance'ini kullanmalidir.

Args:
    prefix: Metrik adi oneki (varsayilan: "rag_pipeline").

Kullanim:
    m = MetricsCollector()
    m.record_doc_processed(5)
    print(m.format_prometheus())

Performance:
    Her kayit O(1). Prometheus formatlama metrik sayisina gore O(n).

**Methods:** 15

### `MetricsCollector.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 163–231 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, prefix: str = "rag_pipeline") -> None:
```

**Calls:** `time()`, `Lock()`, `Counter()`, `Histogram()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_doc_processed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 237–246 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def record_doc_processed(self, chunk_count: int = 0) -> None:
```

Dokuman islendiginde kaydet.

Args:
    chunk_count: Uretilen chunk sayisi.

**Calls:** `inc()`, `float()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_doc_failed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 248–251 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_doc_failed(self) -> None:
```

Dokuman basarisiz oldugunda kaydet.

**Calls:** `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_embedding()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 253–261 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_embedding(self, duration: float, doc_count: int = 1) -> None:
```

Embedding islemini kaydet.

Args:
    duration: Islem suresi (saniye).
    doc_count: Islenen dokuman sayisi.

**Calls:** `observe()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_chunking()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 263–270 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_chunking(self, duration: float) -> None:
```

Chunking islemini kaydet.

Args:
    duration: Islem suresi (saniye).

**Calls:** `observe()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 272–281 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_endpoint()`, `record_search()` |

**Signature:**
```python
def record_search(self, duration: float, result_count: int = 0) -> None:
```

Arama sorgusunu kaydet.

Args:
    duration: Sorgu suresi (saniye).
    result_count: Donen sonuc sayisi.

**Calls:** `observe()`, `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_cache_hit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 283–286 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_cache_hit(self) -> None:
```

Cache hit olayini kaydet.

**Calls:** `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_cache_miss()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 288–291 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_cache_miss(self) -> None:
```

Cache miss olayini kaydet.

**Calls:** `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_route_decision()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 293–303 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_route_decision(self, path_type: str, duration: float) -> None:
```

Yonlendirme (Fast vs Smart) ve suresini kaydet.

Args:
    path_type: "fast" veya "smart"
    duration: Arama islem suresi

**Calls:** `observe()`, `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_stream_chunk()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 305–308 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_stream_chunk(self) -> None:
```

Stream chunk kaydet.

**Calls:** `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_stream_error()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 310–313 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def record_stream_error(self) -> None:
```

Stream hatasi kaydet.

**Calls:** `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_stream_disconnect()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 315–318 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `rag_stream_endpoint()` |

**Signature:**
```python
def record_stream_disconnect(self) -> None:
```

Stream client kopmasi kaydet.

**Calls:** `inc()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.record_stream_ttfb()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 320–323 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `rag_stream_endpoint()` |

**Signature:**
```python
def record_stream_ttfb(self, duration: float) -> None:
```

Stream ilk bayt suresi kaydet.

**Calls:** `observe()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.format_prometheus()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 329–381 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `start_http_server()`, `format_prometheus()`, `metrics_prometheus_endpoint()` |

**Signature:**
```python
def format_prometheus(self) -> str:
```

Tum metrikleri Prometheus formatinda dondur.

Returns:
    str: Tum metriklerin '# HELP ... # TYPE ... value' formatinda
         birlestirilmis hali.

**Calls:** `time()`, `format()`, `append()`, `join()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`


### `MetricsCollector.get_summary()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/metrics.py` |
| **Line** | 383–418 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_get_real_timeseries()`, `get_cache_performance()`, `get_summary()`, `get_metrics()` |

**Signature:**
```python
def get_summary(self) -> dict[str, Any]:
```

Metrik ozetini JSON-uyumlu formatta dondur.

Returns:
    Dict: Sayac degerleri ve histogram ozetleri.

**Calls:** `time()`

**Imports:** `logging`, `threading`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `http.server.BaseHTTPRequestHandler`, `http.server.HTTPServer`

