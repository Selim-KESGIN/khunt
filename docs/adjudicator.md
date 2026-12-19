# adjudicator.py
**Path:** `/home/gm/_rag_system_pro/agents/adjudicator.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `agent_framework.state_machine.AgentState`
- `asyncio`
- `llm_service.LLMService`
- `logging`

## Class: `AdjudicatorAgent`

Adjudicator Agent: Nihai Yaniti Uretir (Synthesis & Disclaimer).

Yapisal Olarak:
1. Researcher ve Auditor'dan gelen 'Verified' kanitlari alir.
2. LLM kullanarak RAG template'i ile son kullaniciya metin yazar.
3. Guven skoru (Confidence) hesaplar.
4. Yasal uyari (Disclaimer) ekler.

**Methods:** 2

### `AdjudicatorAgent.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/adjudicator.py` |
| **Line** | 19–25 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Calls:** `LLMService()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`


### `AdjudicatorAgent.__call__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/adjudicator.py` |
| **Line** | 27–89 |
| **Type** | method |
| **Complexity** | 6  |

**Signature:**
```python
async def __call__(self, state: AgentState) -> tuple[AgentState, str]:
```

**Calls:** `str()`, `min()`, `get()`, `update()`, `to_thread()`, `error()`, `len()`, `lower()`, `info()`, `strip()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`

