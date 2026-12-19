# definition_agent.py
**Path:** `/home/gm/_rag_system_pro/agents/definition_agent.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 4

---

## Imports

- `agent_framework.state_machine.AgentState`
- `asyncio`
- `llm_service.LLMService`
- `logging`

## Class: `DefinitionAgent`

Definition Agent (Hukuki Terim Ajanı): On-Demand Calisir.

Yapisal Olarak:
1. Researcher veya Auditor tarafindan "Anlasilmayan Terim" bildirildiginde calisir.
2. Hukuki lügat / sözlük araması veya LLM extraction ile terimin baglamsal
   karsiligini bulur.
3. State'e `definitions` olarak ekler ve talep eden ajana geri doner.

**Methods:** 3

### `DefinitionAgent.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/definition_agent.py` |
| **Line** | 19–20 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Calls:** `LLMService()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`


### `DefinitionAgent.__call__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/definition_agent.py` |
| **Line** | 22–48 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
async def __call__(self, state: AgentState) -> tuple[AgentState, str]:
```

**Calls:** `get()`, `update()`, `_define_term()`, `info()`, `warning()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`


### `DefinitionAgent._define_term()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/definition_agent.py` |
| **Line** | 50–69 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__call__()` |

**Signature:**
```python
async def _define_term(self, term: str, context_query: str) -> str:
```

LLM kullanarak terimi baglamsal olarak tanimlar (veya DB sorgusu yapar).

**Calls:** `to_thread()`, `error()`, `strip()`

**Imports:** `asyncio`, `logging`, `agent_framework.state_machine.AgentState`, `llm_service.LLMService`

