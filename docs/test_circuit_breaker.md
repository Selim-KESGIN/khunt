# test_circuit_breaker.py
**Path:** `/home/gm/_rag_system_pro/tests/test_circuit_breaker.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `pytest`
- `resilience.circuit_breaker.CircuitBreaker`
- `resilience.circuit_breaker.CircuitBreakerOpenException`
- `resilience.circuit_breaker.CircuitState`
- `time`
- `unittest.mock.MagicMock`

## Functions

### `test_circuit_breaker_initial_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circuit_breaker.py` |
| **Line** | 10–20 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_circuit_breaker_initial_state():
```

**Calls:** `get_state()`, `CircuitBreaker()`, `call()`

**Imports:** `time`, `unittest.mock.MagicMock`, `pytest`, `resilience.circuit_breaker.CircuitBreaker`, `resilience.circuit_breaker.CircuitBreakerOpenException`, `resilience.circuit_breaker.CircuitState`


### `test_circuit_breaker_open_state()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circuit_breaker.py` |
| **Line** | 22–38 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_circuit_breaker_open_state():
```

**Calls:** `ValueError()`, `get_state()`, `CircuitBreaker()`, `raises()`, `range()`, `call()`

**Imports:** `time`, `unittest.mock.MagicMock`, `pytest`, `resilience.circuit_breaker.CircuitBreaker`, `resilience.circuit_breaker.CircuitBreakerOpenException`, `resilience.circuit_breaker.CircuitState`


### `test_circuit_breaker_half_open_to_closed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circuit_breaker.py` |
| **Line** | 40–62 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_circuit_breaker_half_open_to_closed():
```

**Calls:** `ValueError()`, `get_state()`, `CircuitBreaker()`, `raises()`, `range()`, `call()`, `sleep()`

**Imports:** `time`, `unittest.mock.MagicMock`, `pytest`, `resilience.circuit_breaker.CircuitBreaker`, `resilience.circuit_breaker.CircuitBreakerOpenException`, `resilience.circuit_breaker.CircuitState`


### `test_circuit_breaker_half_open_to_open()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circuit_breaker.py` |
| **Line** | 64–88 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_circuit_breaker_half_open_to_open():
```

**Calls:** `ValueError()`, `get_state()`, `CircuitBreaker()`, `raises()`, `range()`, `call()`, `sleep()`

**Imports:** `time`, `unittest.mock.MagicMock`, `pytest`, `resilience.circuit_breaker.CircuitBreaker`, `resilience.circuit_breaker.CircuitBreakerOpenException`, `resilience.circuit_breaker.CircuitState`


### `test_circuit_breaker_redis_distributed()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_circuit_breaker.py` |
| **Line** | 90–105 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_circuit_breaker_redis_distributed():
```

**Calls:** `assert_called()`, `MagicMock()`, `_set_state()`, `CircuitBreaker()`, `get_state()`, `assert_any_call()`

**Imports:** `time`, `unittest.mock.MagicMock`, `pytest`, `resilience.circuit_breaker.CircuitBreaker`, `resilience.circuit_breaker.CircuitBreakerOpenException`, `resilience.circuit_breaker.CircuitState`

