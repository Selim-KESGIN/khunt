# state_machine.py
**Path:** `/home/gm/_rag_system_pro/agent_framework/state_machine.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 11

---

## Imports

- `collections.abc.Callable`
- `copy`
- `hashlib`
- `inspect`
- `json`
- `logging`
- `typing.Any`

## Class: `AgentState`

Immutable state snapshot for agent execution.

Prevents race conditions and corruption during multi-step reasoning.

**Methods:** 5

### `AgentState.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 16–18 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, data: dict[str, Any]):
```

**Calls:** `deepcopy()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `AgentState.data()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 21–23 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `execute_write()`, `execute_read()` |

**Signature:**
```python
def data(self) -> dict[str, Any]:
```

Return a copy of the data to prevent accidental modification.

**Calls:** `deepcopy()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `AgentState.update()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 25–29 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run()`, `import_kararlar_and_citations()`, `_search_internal()`, `scan_project()`, `test_update_validation()`, `node_researcher()`, `node_auditor()`, `node_adjudicate()` |

**Signature:**
```python
def update(self, updates: dict[str, Any]) -> 'AgentState':
```

Return a new AgentState with updated values.

**Calls:** `update()`, `AgentState()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `AgentState.hash()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 31–35 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `encode_single()`, `main()`, `test_state_immutability()`, `__repr__()` |

**Signature:**
```python
def hash(self) -> str:
```

Return a deterministic hash of the state for debugging and deduplication.

**Calls:** `dumps()`, `encode()`, `sha256()`, `hexdigest()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `AgentState.__repr__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 37–38 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __repr__(self) -> str:
```

**Calls:** `hash()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


## Class: `StateGraph`

Directed graph for agent orchestration with cycle detection.

**Methods:** 4

### `StateGraph.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 44–48 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, max_iterations: int = 3):
```

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `StateGraph.add_node()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 50–58 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_linear_flow()`, `test_cycle_detection()`, `__init__()` |

**Signature:**
```python
def add_node(self, name: str, func: Callable[[AgentState], tuple[AgentState, str]]):
```

Add a node (agent executable unit).

Args:
    name: Name of the node.
    func: Function that takes AgentState, performs work, and returns 
          (new AgentState, next_node_name).

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `StateGraph.set_entry_point()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 60–64 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_linear_flow()`, `test_cycle_detection()`, `__init__()` |

**Signature:**
```python
def set_entry_point(self, name: str):
```

Set the starting node of the graph.

**Calls:** `ValueError()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`


### `StateGraph.arun()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/state_machine.py` |
| **Line** | 66–129 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `test_linear_flow()`, `test_cycle_detection()`, `run()` |

**Signature:**
```python
async def arun(self, initial_state: dict[str, Any]) -> AgentState:
```

Run the graph asynchronously with cycle detection.

**Calls:** `str()`, `ValueError()`, `fromkeys()`, `error()`, `update()`, `critical()`, `AgentState()`, `iscoroutine()`, `debug()`, `func()`

**Imports:** `copy`, `hashlib`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`

