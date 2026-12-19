# test_fact_verification.py
**Path:** `/home/gm/_rag_system_pro/tests/test_fact_verification.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `memory.semantic_memory.Fact`
- `memory.semantic_memory.SemanticMemory`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fact_verification.py` |
| **Line** | 8–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`


### `test_entailment_pass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fact_verification.py` |
| **Line** | 14–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_entailment_pass(mock_llm):
```

**Calls:** `Fact()`, `SemanticMemory()`, `verify_fact()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`


### `test_contradiction_detection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fact_verification.py` |
| **Line** | 29–40 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_contradiction_detection(mock_llm):
```

**Calls:** `Fact()`, `SemanticMemory()`, `verify_fact()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`


### `test_user_confirmed_skip()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_fact_verification.py` |
| **Line** | 42–52 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_user_confirmed_skip(mock_llm):
```

**Calls:** `Fact()`, `SemanticMemory()`, `verify_fact()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `memory.semantic_memory.Fact`, `memory.semantic_memory.SemanticMemory`

