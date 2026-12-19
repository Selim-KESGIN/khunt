# test_hallucination_guard.py
**Path:** `/home/gm/_rag_system_pro/tests/test_hallucination_guard.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `memory.hallucination_guard.HallucinationGuard`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hallucination_guard.py` |
| **Line** | 8–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.hallucination_guard.HallucinationGuard`


### `test_read_guard_entailment()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hallucination_guard.py` |
| **Line** | 14–20 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_read_guard_entailment(mock_llm):
```

**Calls:** `check_read_hallucination()`, `HallucinationGuard()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.hallucination_guard.HallucinationGuard`


### `test_read_guard_contradiction()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hallucination_guard.py` |
| **Line** | 22–28 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_read_guard_contradiction(mock_llm):
```

**Calls:** `check_read_hallucination()`, `HallucinationGuard()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.hallucination_guard.HallucinationGuard`


### `test_write_guard()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hallucination_guard.py` |
| **Line** | 30–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_write_guard():
```

**Calls:** `check_write_hallucination()`, `HallucinationGuard()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.hallucination_guard.HallucinationGuard`


### `test_trace_propagation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hallucination_guard.py` |
| **Line** | 44–50 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_trace_propagation():
```

**Calls:** `propagate_trace()`, `HallucinationGuard()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.hallucination_guard.HallucinationGuard`

