# circuit_breaker.py
**Path:** `/home/gm/_rag_system_pro/resilience/circuit_breaker.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 16

---

## Imports

- `collections.abc.Callable`
- `enum.Enum`
- `logging`
- `threading`
- `time`
- `typing.Any`

## Class: `CircuitBreaker`

Thread-safe ve (opsiyonel) Redis tabanli Distributed Circuit Breaker.

Belirli bir hata esigine ulasildiginda sistemi korumak amaciyla
devreyi acar (OPEN). Belirlenen timeout suresi dolduktan sonra
yari-acik (HALF_OPEN) duruma gecer ve sistemi test eder.
Test basarili olursa kapanir (CLOSED), basarisiz olursa
tekrar acilir (OPEN).

**Methods:** 12

### `CircuitBreaker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 30–47 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `Lock()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker._get_redis_key()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 49–50 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `get_state()`, `_set_state()`, `_reset_failures()`, `_increment_failures()`, `_mark_failure_time()`, `_get_last_failure_time()` |

**Signature:**
```python
def _get_redis_key(self, suffix: str) -> str:
```

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker.get_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 52–65 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_circuit_breaker_initial_state()`, `test_circuit_breaker_open_state()`, `test_circuit_breaker_half_open_to_closed()`, `test_circuit_breaker_half_open_to_open()`, `test_circuit_breaker_redis_distributed()`, `record_success()`, `record_failure()`, `check_state()` |

**Signature:**
```python
def get_state(self) -> CircuitState:
```

Mevcut durumu dondurur.

**Calls:** `get()`, `_get_redis_key()`, `decode()`, `isinstance()`, `CircuitState()`, `warning()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker._set_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 67–78 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_circuit_breaker_redis_distributed()`, `record_success()`, `record_failure()`, `check_state()` |

**Signature:**
```python
def _set_state(self, state: CircuitState):
```

Durumu gunceller.

**Calls:** `warning()`, `_get_redis_key()`, `set()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker._reset_failures()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 80–89 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `record_success()` |

**Signature:**
```python
def _reset_failures(self) -> None:
```

Reset failure counter in Redis (with local fallback).

**Calls:** `warning()`, `_get_redis_key()`, `set()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker.record_success()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 91–99 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `generate_stream()`, `call()` |

**Signature:**
```python
def record_success(self):
```

Basarili islemi kaydeder. HALF_OPEN ise CLOSED yapar.

**Calls:** `_reset_failures()`, `get_state()`, `info()`, `_set_state()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker.record_failure()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 101–117 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `process_event()`, `generate_stream()`, `test_record_failure()`, `test_dlq_integration()`, `call()` |

**Signature:**
```python
def record_failure(self):
```

Basarisiz islemi kaydeder. Esik asilirsa OPEN yapar.

**Calls:** `get_state()`, `_set_state()`, `error()`, `_increment_failures()`, `_mark_failure_time()`, `warning()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker._increment_failures()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 119–128 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `record_failure()` |

**Signature:**
```python
def _increment_failures(self) -> int:
```

**Calls:** `incr()`, `_get_redis_key()`, `warning()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker._mark_failure_time()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 130–139 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `record_failure()` |

**Signature:**
```python
def _mark_failure_time(self):
```

**Calls:** `str()`, `_get_redis_key()`, `time()`, `set()`, `warning()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker._get_last_failure_time()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 141–151 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `check_state()` |

**Signature:**
```python
def _get_last_failure_time(self) -> float:
```

**Calls:** `warning()`, `_get_redis_key()`, `get()`, `float()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker.check_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 153–166 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `generate_stream()`, `call()` |

**Signature:**
```python
def check_state(self):
```

Islem yapilip yapilamayacagini kontrol eder. Eger OPEN ise ve sure dolmussa HALF_OPEN'a cevirir.

Raises:
    CircuitBreakerOpenException: Eger devre OPEN ve sure dolmamissa.

**Calls:** `_get_last_failure_time()`, `get_state()`, `_set_state()`, `time()`, `info()`, `CircuitBreakerOpenException()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


### `CircuitBreaker.call()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 168–178 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_generate_with_retry()`, `test_circuit_breaker_initial_state()`, `test_circuit_breaker_open_state()`, `test_circuit_breaker_half_open_to_closed()`, `test_circuit_breaker_half_open_to_open()` |

**Signature:**
```python
def call(self, func: Callable, *args, **kwargs) -> Any:
```

Fonksiyonu circuit breaker korumasiyla cagirir.

**Calls:** `record_failure()`, `func()`, `record_success()`, `check_state()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


## Class: `CircuitBreakerOpenException`

Devre acik oldugunda firlatilir.

**Methods:** 1

### `CircuitBreakerOpenException.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/resilience/circuit_breaker.py` |
| **Line** | 17–18 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, message: str = "Devre acik durumda, istek engellendi"):
```

**Calls:** `super()`, `__init__()`

**Imports:** `logging`, `threading`, `time`, `collections.abc.Callable`, `enum.Enum`, `typing.Any`


## Class: `CircuitState`

**Methods:** 0
