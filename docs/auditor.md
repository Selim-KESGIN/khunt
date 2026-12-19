# auditor.py
**Path:** `/home/gm/_rag_system_pro/agents/auditor.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `agent_framework.state_machine.AgentState`
- `asyncio`
- `llm_service.LLMService`
- `logging`

## Class: `AuditorAgent`

Auditor Agent: Kanitlarin Gecerliligini ve Dogrulugunu Denetler.

Yapisal Olarak:
1. Yürürlük / Mülga Kontrolu (Fact-check)
2. Exact Quote Verifikasyonu
3. Hata bulunursa Researcher'a geri donus (Feedback Loop)

**Methods:** 3

### `AuditorAgent.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/auditor.py` |
| **Line** | 18–20 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, max_rejects: int = 2):
```

**Calls:** `LLMService()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`


### `AuditorAgent.__call__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/auditor.py` |
| **Line** | 22–81 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |

**Signature:**
```python
async def __call__(self, state: AgentState) -> tuple[AgentState, str]:
```

**Calls:** `get()`, `join()`, `update()`, `append()`, `len()`, `_verify_with_llm()`, `lower()`, `info()`, `warning()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`


### `AuditorAgent._verify_with_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/auditor.py` |
| **Line** | 83–108 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__call__()` |

**Signature:**
```python
async def _verify_with_llm(self, text: str) -> tuple[bool, str]:
```

LLM kullanarak mantiksal/gecerlilik kontrolu yapar (Sequential).

**Calls:** `to_thread()`, `error()`, `upper()`, `split()`, `startswith()`, `strip()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`

