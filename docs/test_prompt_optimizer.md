# test_prompt_optimizer.py
**Path:** `/home/gm/_rag_system_pro/tests/test_prompt_optimizer.py`
**Functions:** 5 | **Classes:** 0
**Chunks:** 5

---

## Imports

- `feedback.prompt_optimizer.PromptOptimizer`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_prompt_optimizer.py` |
| **Line** | 8–12 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm():
```

**Calls:** `MagicMock()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.prompt_optimizer.PromptOptimizer`


### `test_initial_prompt()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_prompt_optimizer.py` |
| **Line** | 14–22 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_initial_prompt():
```

**Calls:** `get_active_prompt()`, `len()`, `PromptOptimizer()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.prompt_optimizer.PromptOptimizer`


### `test_record_feedback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_prompt_optimizer.py` |
| **Line** | 24–32 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_record_feedback():
```

**Calls:** `keys()`, `record_feedback()`, `list()`, `PromptOptimizer()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.prompt_optimizer.PromptOptimizer`


### `test_optimize_and_ab_test()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_prompt_optimizer.py` |
| **Line** | 34–49 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_optimize_and_ab_test(mock_llm):
```

**Calls:** `keys()`, `optimize_prompt()`, `len()`, `PromptOptimizer()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.prompt_optimizer.PromptOptimizer`


### `test_rollback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_prompt_optimizer.py` |
| **Line** | 51–63 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rollback(mock_llm):
```

**Calls:** `keys()`, `optimize_prompt()`, `rollback()`, `PromptOptimizer()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `feedback.prompt_optimizer.PromptOptimizer`

