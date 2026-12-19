# test_graceful_degrade.py
**Path:** `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py`
**Functions:** 10 | **Classes:** 0
**Chunks:** 10

---

## Imports

- `api.api.app`
- `fastapi.testclient.TestClient`
- `numpy`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_qdrant_manager()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 11–13 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_qdrant_manager():
```

**Calls:** `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `mock_embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 16–22 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_embedder():
```

**Calls:** `fixture()`, `MagicMock()`, `array()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `mock_db_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 25–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_db_search():
```

**Calls:** `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `mock_redis()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 30–32 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_redis():
```

**Calls:** `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `test_scenario_1_database_kill()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 35–46 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_scenario_1_database_kill(mock_qdrant_manager, mock_db_search):
```

Senaryo 1: PostgreSQL çokerse (BM25 search patlarsa).
Beklenti: Sistem çökmemeli, qdrant (vektör) sonuclarıyla devam etmeli.

**Calls:** `Exception()`, `post()`, `json()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `test_scenario_2_network_drop_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 49–60 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_scenario_2_network_drop_qdrant(mock_qdrant_manager, mock_db_search):
```

Senaryo 2: Qdrant aga ulasilamazsa.
Beklenti: Sistem çökmemeli, sadece BM25 (Postgres) arama sonuclariyla devam etmeli.

**Calls:** `post()`, `TimeoutError()`, `json()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `test_scenario_3_llm_down()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 63–78 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_scenario_3_llm_down(mock_qdrant_manager, mock_db_search):
```

Senaryo 3: LLM Servisine erisilemezse (Circuit Breaker Open).
Beklenti: RAG endpointi exception yakalayip 500 veya 503 fallback yapmalı, 
uygulama tamamen crash olmamali.

**Calls:** `Exception()`, `post()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `test_scenario_4_redis_partition()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 81–91 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_scenario_4_redis_partition(mock_redis):
```

Senaryo 4: Redis coktügünde / erisilemez oldugunda.
Beklenti: Rate limiter veya cache sistemi exception yakalayip islemi blocklamamali, pass gecmeli.

**Calls:** `Exception()`, `get()`, `json()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `test_scenario_5_cpu_spike_timeout()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 94–104 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_scenario_5_cpu_spike_timeout(mock_qdrant_manager, mock_db_search):
```

Senaryo 5: Donanim (CPU) Spike yuzunden componentlerin yavas yanit vermesi.
Beklenti: Her şey Timeout'a düsünce uygulamanin timeoutlari handle edip crash olmamasi.

**Calls:** `post()`, `TimeoutError()`, `json()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`


### `test_scenario_6_hack_ddos_rate_limit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/chaos/test_graceful_degrade.py` |
| **Line** | 107–116 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_scenario_6_hack_ddos_rate_limit():
```

Senaryo 6: Hack / DDoS Girisimi Simülasyonu.
Beklenti: Ayni IP'den pes pese gonderilen asiri sayida istek sistemi kitlemeden handle edilmeli.

**Calls:** `append()`, `len()`, `get()`, `range()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `numpy`, `pytest`, `api.api.app`, `fastapi.testclient.TestClient`

