# context_manager.py
**Path:** `/home/gm/_rag_system_pro/agent_framework/context_manager.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `logging`
- `typing.Any`

## Class: `ContextManager`

Context Manager: LLM Token Penceresini Yonetir.

Yapisal Olarak:
1. Sisteme eklenecek olan metinlerin (kanitlarin vs.) token sayisini tahmin eder.
2. Limit asiliyorsa (Orn: 128k context Mistral-Nemo) budama (pruning) yapar.

**Methods:** 3

### `ContextManager.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/context_manager.py` |
| **Line** | 14–15 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, max_tokens: int = 120000): # Default for Mistral-Nemo is 128k, safe margin 120k
```

**Imports:** `logging`, `typing.Any`


### `ContextManager.estimate_tokens()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/context_manager.py` |
| **Line** | 17–19 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `prune_context()` |

**Signature:**
```python
def estimate_tokens(self, text: str) -> int:
```

Basit token tahmini: 1 kelime ~ 1.3 token veya 1 token ~ 4 karakter.

**Calls:** `len()`

**Imports:** `logging`, `typing.Any`


### `ContextManager.prune_context()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/context_manager.py` |
| **Line** | 21–47 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def prune_context(self, evidence_list: list[dict[str, Any]], query_tokens: int = 500) -> list[dict[str, Any]]:
```

Eger evidence listesi max_tokens'i asiyorsa en dusuk scorlulari budar.

**Calls:** `get()`, `append()`, `estimate_tokens()`, `len()`, `sorted()`, `info()`, `warning()`

**Imports:** `logging`, `typing.Any`

