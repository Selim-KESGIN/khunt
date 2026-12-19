# pipeline.py
**Path:** `/home/gm/_rag_system_pro/agents/pipeline.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `agent_framework.context_manager.ContextManager`
- `agent_framework.message_bus.MessageBus`
- `agent_framework.state_machine.StateGraph`
- `agents.adjudicator.AdjudicatorAgent`
- `agents.auditor.AuditorAgent`
- `agents.definition_agent.DefinitionAgent`
- `agents.researcher.ResearcherAgent`
- `logging`
- `typing.Any`

## Class: `LegalRAGPipeline`

End-to-End Multi-Agent Hukuki RAG Boru Hatti.

**Methods:** 2

### `LegalRAGPipeline.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/pipeline.py` |
| **Line** | 17–37 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Calls:** `set_entry_point()`, `ResearcherAgent()`, `AdjudicatorAgent()`, `StateGraph()`, `AuditorAgent()`, `MessageBus()`, `ContextManager()`, `add_node()`, `DefinitionAgent()`

**Imports:** `logging`, `typing.Any`, `agent_framework.context_manager.ContextManager`, `agent_framework.message_bus.MessageBus`, `agent_framework.state_machine.StateGraph`, `agents.adjudicator.AdjudicatorAgent`, `agents.auditor.AuditorAgent`, `agents.definition_agent.DefinitionAgent`


### `LegalRAGPipeline.run()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agents/pipeline.py` |
| **Line** | 39–83 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `handle_ingest()`, `main()`, `run_shadow_index()`, `_encode_single()`, `run()`, `setup_schema()`, `execute_write()`, `execute_read()` |

**Signature:**
```python
async def run(self, query: str) -> dict[str, Any]:
```

Ajan boru hattini asenkron olarak calistirir.

Args:
    query: Kullanicinin hukuki sorusu.
    
Returns:
    Dict: Nihai sonuc (cevap, guven skoru, kanitlar).

**Calls:** `str()`, `arun()`, `get()`, `critical()`, `len()`, `info()`

**Imports:** `logging`, `typing.Any`, `agent_framework.context_manager.ContextManager`, `agent_framework.message_bus.MessageBus`, `agent_framework.state_machine.StateGraph`, `agents.adjudicator.AdjudicatorAgent`, `agents.auditor.AuditorAgent`, `agents.definition_agent.DefinitionAgent`

