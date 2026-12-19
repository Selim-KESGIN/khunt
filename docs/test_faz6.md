# test_faz6.py
**Path:** `/home/gm/_rag_system_pro/tests/test_faz6.py`
**Functions:** 0 | **Classes:** 5
**Chunks:** 18

---

## Imports

- `ast`
- `os`
- `unittest`

## Class: `TestFaz6Backup`

6.4: Backup.

**Methods:** 1

### `TestFaz6Backup.test_backup_script()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 72–77 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_backup_script(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


## Class: `TestFaz6Docker`

6.1: Docker Compose uretim.

**Methods:** 4

### `TestFaz6Docker.test_docker_compose_services()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 22–27 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_docker_compose_services(self):
```

**Calls:** `open()`, `read()`, `assertIn()`, `join()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6Docker.test_api_healthcheck()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 29–33 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_api_healthcheck(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6Docker.test_dockerfile_api()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 35–39 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_dockerfile_api(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6Docker.test_dockerfile_ui()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 41–44 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_dockerfile_ui(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


## Class: `TestFaz6Docs`

6.6: Dokumantasyon.

**Methods:** 2

### `TestFaz6Docs.test_api_endpoints_md()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 110–116 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_api_endpoints_md(self):
```

**Calls:** `open()`, `read()`, `assertIn()`, `join()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6Docs.test_openapi_ref()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 118–122 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_openapi_ref(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


## Class: `TestFaz6Monitoring`

6.3: Monitoring & alerting.

**Methods:** 3

### `TestFaz6Monitoring.test_prometheus_config()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 50–54 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_prometheus_config(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6Monitoring.test_alert_rules()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 56–61 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_alert_rules(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6Monitoring.test_grafana_datasource()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 63–66 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_grafana_datasource(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`

**Imports:** `ast`, `os`, `unittest`


## Class: `TestFaz6RateLimiter`

6.5: Rate limiting.

**Methods:** 3

### `TestFaz6RateLimiter.test_rate_limiter_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 83–90 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_rate_limiter_class(self):
```

**Calls:** `read()`, `join()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `parse()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6RateLimiter.test_is_allowed_method()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 92–99 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_is_allowed_method(self):
```

**Calls:** `read()`, `join()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `parse()`

**Imports:** `ast`, `os`, `unittest`


### `TestFaz6RateLimiter.test_redis_fallback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_faz6.py` |
| **Line** | 101–104 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_redis_fallback(self):
```

**Calls:** `assertIn()`, `read()`, `join()`, `open()`, `lower()`

**Imports:** `ast`, `os`, `unittest`

