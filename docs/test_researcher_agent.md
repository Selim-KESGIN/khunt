# test_researcher_agent.py
**Path:** `/home/gm/_rag_system_pro/tests/test_researcher_agent.py`
**Functions:** 4 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `agent_framework.state_machine.AgentState`
- `agents.researcher.ResearcherAgent`
- `dataclasses.dataclass`
- `llm_service.LLMResponse`
- `pytest`
- `unittest.mock.MagicMock`
- `unittest.mock.patch`

## Functions

### `mock_search_engine()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_researcher_agent.py` |
| **Line** | 17–25 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def mock_search_engine():
```

**Calls:** `MagicMock()`, `DummySearchResult()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.researcher.ResearcherAgent`, `llm_service.LLMResponse`


### `mock_llm_service()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_researcher_agent.py` |
| **Line** | 28–40 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def mock_llm_service():
```

**Calls:** `LLMResponse()`, `MagicMock()`, `get()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.researcher.ResearcherAgent`, `llm_service.LLMResponse`


### `test_researcher_agent_full_flow()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_researcher_agent.py` |
| **Line** | 43–68 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_researcher_agent_full_flow(mock_search_engine, mock_llm_service):
```

**Calls:** `agent()`, `ResearcherAgent()`, `get()`, `len()`, `AgentState()`, `patch()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.researcher.ResearcherAgent`, `llm_service.LLMResponse`


### `test_researcher_no_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_researcher_agent.py` |
| **Line** | 71–76 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_researcher_no_query():
```

**Calls:** `agent()`, `AgentState()`, `ResearcherAgent()`

**Imports:** `dataclasses.dataclass`, `unittest.mock.MagicMock`, `unittest.mock.patch`, `pytest`, `agent_framework.state_machine.AgentState`, `agents.researcher.ResearcherAgent`, `llm_service.LLMResponse`


## Class: `DummySearchResult`

**Methods:** 0
