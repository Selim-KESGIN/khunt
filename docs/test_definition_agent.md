# test_definition_agent.py
**Path:** `/home/gm/_rag_system_pro/tests/test_definition_agent.py`
**Functions:** 3 | **Classes:** 0
**Chunks:** 3

---

## Imports

- `agent_framework.state_machine.AgentState`
- `agents.definition_agent.DefinitionAgent`
- `llm_service.LLMResponse`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm_service()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_definition_agent.py` |
| **Line** | 10–15 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm_service():
```

**Calls:** `LLMResponse()`, `MagicMock()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.definition_agent.DefinitionAgent`, `llm_service.LLMResponse`


### `test_definition_agent_no_terms()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_definition_agent.py` |
| **Line** | 18–25 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_definition_agent_no_terms():
```

**Calls:** `agent()`, `AgentState()`, `get()`, `DefinitionAgent()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.definition_agent.DefinitionAgent`, `llm_service.LLMResponse`


### `test_definition_agent_with_terms()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_definition_agent.py` |
| **Line** | 28–42 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_definition_agent_with_terms(mock_llm_service):
```

**Calls:** `agent()`, `len()`, `AgentState()`, `DefinitionAgent()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.definition_agent.DefinitionAgent`, `llm_service.LLMResponse`

