# prompt_optimizer.py
**Path:** `/home/gm/_rag_system_pro/feedback/prompt_optimizer.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `llm_service.LLMService`
- `logging`
- `random`
- `typing.Any`
- `uuid`

## Class: `PromptOptimizer`

**Methods:** 5

### `PromptOptimizer.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/prompt_optimizer.py` |
| **Line** | 15–29 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, initial_prompt: str) -> None:
```

**Calls:** `uuid4()`

**Imports:** `logging`, `random`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `PromptOptimizer.get_active_prompt()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/prompt_optimizer.py` |
| **Line** | 31–46 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_initial_prompt()` |

**Signature:**
```python
def get_active_prompt(self) -> tuple[str, str]:
```

A/B test agirliklarina gore aktif bir prompt secer.

Returns:
    Tuple[str, str]: (prompt_id, template_text)

**Calls:** `values()`, `choices()`

**Imports:** `logging`, `random`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `PromptOptimizer.record_feedback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/prompt_optimizer.py` |
| **Line** | 48–54 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_record_feedback()` |

**Signature:**
```python
def record_feedback(self, prompt_id: str, is_positive: bool) -> None:
```

Kullanilan prompt'un basari metrigini gunceller.

**Imports:** `logging`, `random`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `PromptOptimizer.optimize_prompt()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/prompt_optimizer.py` |
| **Line** | 56–107 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_optimize_and_ab_test()`, `test_rollback()` |

**Signature:**
```python
def optimize_prompt(self, bad_feedback_list: list[dict[str, str]]) -> str | None:
```

Negatif geri bildirimleri kullanarak LLM'den yeni prompt onerisi alir.

**Calls:** `join()`, `get()`, `values()`, `error()`, `generate()`, `LLMService()`, `info()`, `strip()`, `uuid4()`

**Imports:** `logging`, `random`, `uuid`, `typing.Any`, `llm_service.LLMService`


### `PromptOptimizer.rollback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/feedback/prompt_optimizer.py` |
| **Line** | 109–125 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `consume_tokens()`, `publish_event()`, `register()`, `start_processing()`, `mark_completed()`, `mark_failed()`, `recover_zombie_records()`, `add()` |

**Signature:**
```python
def rollback(self, prompt_id: str) -> bool:
```

Yeni bir prompt basarisiz olursa iptal edip trafigi V1'e (Ana) dondurur.

**Calls:** `values()`, `info()`, `len()`

**Imports:** `logging`, `random`, `uuid`, `typing.Any`, `llm_service.LLMService`

