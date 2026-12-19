# researcher.py
**Path:** `/home/gm/_rag_system_pro/agents/researcher.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `agent_framework.state_machine.AgentState`
- `asyncio`
- `dataclasses`
- `hashlib`
- `hybrid_search.HybridSearchEngine`
- `llm_service.LLMService`
- `logging`
- `re`
- `typing.Any`

## Class: `ResearcherAgent`

Researcher Agent: Toplar, Birlestirir ve Ozetler.

Yapisal Olarak:
1. Arama (HybridSearch)
2. Deduplication (Tekrarlari eleme)
3. Self-Check (Bulunan sonuclarin LLM tarafindan elenmesi)

**Methods:** 4

### `ResearcherAgent.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/researcher.py` |
| **Line** | 20–24 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Calls:** `HybridSearchEngine()`, `LLMService()`

**Imports:** `asyncio`, `logging`, `typing.Any`, `agent_framework.state_machine.AgentState`, `hybrid_search.HybridSearchEngine`, `llm_service.LLMService`, `dataclasses`, `hashlib`


### `ResearcherAgent.__call__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/researcher.py` |
| **Line** | 26–89 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
async def __call__(self, state: AgentState) -> tuple[AgentState, str]:
```

Node execution function for StateGraph.

**Calls:** `asdict()`, `get()`, `update()`, `error()`, `to_thread()`, `_deduplicate()`, `append()`, `list()`, `len()`, `_score_relevance()`

**Imports:** `asyncio`, `logging`, `typing.Any`, `agent_framework.state_machine.AgentState`, `hybrid_search.HybridSearchEngine`, `llm_service.LLMService`, `dataclasses`, `hashlib`


### `ResearcherAgent._deduplicate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/researcher.py` |
| **Line** | 91–105 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__call__()` |

**Signature:**
```python
def _deduplicate(self, results: list[Any]) -> list[Any]:
```

Deduplicates results based on text snippet hash.

**Calls:** `encode()`, `getattr()`, `hexdigest()`, `md5()`, `set()`, `append()`, `add()`

**Imports:** `asyncio`, `logging`, `typing.Any`, `agent_framework.state_machine.AgentState`, `hybrid_search.HybridSearchEngine`, `llm_service.LLMService`, `dataclasses`, `hashlib`


### `ResearcherAgent._score_relevance()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/researcher.py` |
| **Line** | 107–141 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__call__()` |

**Signature:**
```python
async def _score_relevance(self, query: str, evidence: dict[str, Any]) -> float:
```

Asks the LLM to score relevance 0.0 to 1.0 sequentially.

**Calls:** `group()`, `get()`, `to_thread()`, `error()`, `float()`, `search()`, `strip()`, `warning()`

**Imports:** `asyncio`, `logging`, `typing.Any`, `agent_framework.state_machine.AgentState`, `hybrid_search.HybridSearchEngine`, `llm_service.LLMService`, `dataclasses`, `hashlib`

