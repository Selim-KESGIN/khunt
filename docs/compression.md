# compression.py
**Path:** `/home/gm/_rag_system_pro/memory/compression.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `json`
- `llm_service.LLMService`
- `logging`
- `re`
- `typing.Any`

## Class: `StructuredCompressor`

Icerikten yapisal (Triple) bilgi cikararak kayiplari onleyen kompresor.

**Methods:** 3

### `StructuredCompressor.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/compression.py` |
| **Line** | 16–17 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, token_limit: int = 8000) -> None:
```

**Imports:** `json`, `logging`, `typing.Any`, `llm_service.LLMService`, `re`, `llm_service.LLMService`


### `StructuredCompressor.extract_facts()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/compression.py` |
| **Line** | 19–52 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `test_fact_extraction()`, `test_extraction_fail_safe()`, `recursive_summarize()` |

**Signature:**
```python
def extract_facts(self, text: str) -> list[dict[str, Any]]:
```

LLM yardimiyla metinden (Subject, Predicate, Object) factleri cikarir.

**Calls:** `loads()`, `group()`, `error()`, `generate()`, `LLMService()`, `search()`

**Imports:** `json`, `logging`, `typing.Any`, `llm_service.LLMService`, `re`, `llm_service.LLMService`


### `StructuredCompressor.recursive_summarize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/compression.py` |
| **Line** | 54–108 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `test_trigger_threshold()`, `test_loss_prevention()`, `test_full_memory_pipeline()` |

**Signature:**
```python
def recursive_summarize(self, current_summary: str, new_messages: list[dict[str, str]]) -> str:
```

Yeni mesajlari eski ozetle birlestirerek yeni bir ozet olusturur.
Fact kayiplarini onlemek icin once fact extraction yapilir.

**Calls:** `join()`, `get()`, `error()`, `extract_facts()`, `generate()`, `len()`, `split()`, `LLMService()`

**Imports:** `json`, `logging`, `typing.Any`, `llm_service.LLMService`, `re`, `llm_service.LLMService`

