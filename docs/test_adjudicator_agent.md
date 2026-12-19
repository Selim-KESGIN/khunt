# test_adjudicator_agent.py
**Path:** `/home/gm/_rag_system_pro/tests/test_adjudicator_agent.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `agent_framework.state_machine.AgentState`
- `agents.adjudicator.AdjudicatorAgent`
- `llm_service.LLMResponse`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm_service()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_adjudicator_agent.py` |
| **Line** | 10–16 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_llm_service():
```

**Calls:** `LLMResponse()`, `MagicMock()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.adjudicator.AdjudicatorAgent`, `llm_service.LLMResponse`


### `test_adjudicator_no_evidence()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_adjudicator_agent.py` |
| **Line** | 19–28 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_adjudicator_no_evidence():
```

**Calls:** `AdjudicatorAgent()`, `AgentState()`, `agent()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.adjudicator.AdjudicatorAgent`, `llm_service.LLMResponse`


### `test_adjudicator_with_evidence()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_adjudicator_agent.py` |
| **Line** | 31–45 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_adjudicator_with_evidence(mock_llm_service):
```

**Calls:** `AdjudicatorAgent()`, `AgentState()`, `agent()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.adjudicator.AdjudicatorAgent`, `llm_service.LLMResponse`


### `test_adjudicator_low_confidence_fallback()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_adjudicator_agent.py` |
| **Line** | 48–64 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_adjudicator_low_confidence_fallback():
```

**Calls:** `agent()`, `LLMResponse()`, `MagicMock()`, `AdjudicatorAgent()`, `AgentState()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.adjudicator.AdjudicatorAgent`, `llm_service.LLMResponse`

