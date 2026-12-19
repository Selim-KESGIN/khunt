# test_agent_state_machine.py
**Path:** `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py`
**Functions:** 6 | **Classes:** 0
**Chunks:** 6

---

## Imports

- `agent_framework.state_machine.AgentState`
- `agent_framework.state_machine.StateGraph`
- `pytest`

## Functions

### `node_researcher()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py` |
| **Line** | 7–9 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def node_researcher(state: AgentState) -> tuple[AgentState, str]:
```

**Calls:** `update()`

**Imports:** `pytest`, `agent_framework.state_machine.AgentState`, `agent_framework.state_machine.StateGraph`


### `node_auditor()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py` |
| **Line** | 11–16 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
async def node_auditor(state: AgentState) -> tuple[AgentState, str]:
```

**Calls:** `update()`, `get()`

**Imports:** `pytest`, `agent_framework.state_machine.AgentState`, `agent_framework.state_machine.StateGraph`


### `node_adjudicate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py` |
| **Line** | 18–20 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def node_adjudicate(state: AgentState) -> tuple[AgentState, str]:
```

**Calls:** `update()`

**Imports:** `pytest`, `agent_framework.state_machine.AgentState`, `agent_framework.state_machine.StateGraph`


### `test_linear_flow()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py` |
| **Line** | 23–37 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_linear_flow():
```

**Calls:** `set_entry_point()`, `arun()`, `update()`, `StateGraph()`, `add_node()`

**Imports:** `pytest`, `agent_framework.state_machine.AgentState`, `agent_framework.state_machine.StateGraph`


### `test_cycle_detection()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py` |
| **Line** | 40–54 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_cycle_detection():
```

**Calls:** `add_node()`, `set_entry_point()`, `StateGraph()`, `arun()`

**Imports:** `pytest`, `agent_framework.state_machine.AgentState`, `agent_framework.state_machine.StateGraph`


### `test_state_immutability()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_agent_state_machine.py` |
| **Line** | 57–63 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_state_immutability():
```

**Calls:** `update()`, `AgentState()`, `hash()`

**Imports:** `pytest`, `agent_framework.state_machine.AgentState`, `agent_framework.state_machine.StateGraph`

