# test_api_metrics.py
**Path:** `/home/gm/_rag_system_pro/tests/test_api_metrics.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `ast`
- `glob`
- `os`
- `unittest`

## Class: `TestMetricsEndpointPrometheus`

AST-level: metrics endpoint yapi dogrulama.

**Methods:** 8

### `TestMetricsEndpointPrometheus.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 21–34 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `read()`, `join()`, `open()`, `glob()`, `parse()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_prometheus_endpoint_exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 36–50 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def test_prometheus_endpoint_exists(self):
```

/api/v1/metrics/prometheus endpoint'i tanimlanmis.

**Calls:** `str()`, `assertTrue()`, `walk()`, `getattr()`, `isinstance()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_prometheus_uses_plaintext_response()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 52–55 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_prometheus_uses_plaintext_response(self):
```

Prometheus endpoint'i PlainTextResponse kullanir.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_metrics_dependency_singleton()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 57–67 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_metrics_dependency_singleton(self):
```

MetricsDependency class'inda singleton instance vardir.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_get_metrics_collector_dependency()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 69–76 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_get_metrics_collector_dependency(self):
```

get_metrics_collector() Generator dondurur.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_search_endpoint_uses_metrics()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 78–97 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |

**Signature:**
```python
def test_search_endpoint_uses_metrics(self):
```

search_endpoint metrics_dep dependency'sini alir.

**Calls:** `isinstance()`, `walk()`, `dump()`, `assertTrue()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_metrics_prometheus_content_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 99–102 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_metrics_prometheus_content_type(self):
```

Prometheus endpoint'i text/plain; version=0.0.4 doner.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`


### `TestMetricsEndpointPrometheus.test_format_prometheus_called()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_api_metrics.py` |
| **Line** | 104–107 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_format_prometheus_called(self):
```

metrics_dep.format_prometheus() cagriliyor.

**Calls:** `assertIn()`

**Imports:** `ast`, `os`, `unittest`, `glob`

