# test_auditor_agent.py
**Path:** `/home/gm/_rag_system_pro/tests/test_auditor_agent.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `agent_framework.state_machine.AgentState`
- `agents.auditor.AuditorAgent`
- `llm_service.LLMResponse`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_llm_service()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_auditor_agent.py` |
| **Line** | 10–22 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def mock_llm_service():
```

**Calls:** `LLMResponse()`, `MagicMock()`, `get()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.auditor.AuditorAgent`, `llm_service.LLMResponse`


### `test_auditor_valid_evidence()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_auditor_agent.py` |
| **Line** | 25–38 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_auditor_valid_evidence(mock_llm_service):
```

**Calls:** `agent()`, `AuditorAgent()`, `len()`, `AgentState()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.auditor.AuditorAgent`, `llm_service.LLMResponse`


### `test_auditor_mulga_and_invalid_evidence()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_auditor_agent.py` |
| **Line** | 41–57 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def test_auditor_mulga_and_invalid_evidence(mock_llm_service):
```

**Calls:** `agent()`, `AuditorAgent()`, `len()`, `AgentState()`, `lower()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.auditor.AuditorAgent`, `llm_service.LLMResponse`


### `test_auditor_max_rejects()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_auditor_agent.py` |
| **Line** | 60–74 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_auditor_max_rejects(mock_llm_service):
```

**Calls:** `agent()`, `AuditorAgent()`, `len()`, `AgentState()`, `patch()`

**Imports:** `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.auditor.AuditorAgent`, `llm_service.LLMResponse`

