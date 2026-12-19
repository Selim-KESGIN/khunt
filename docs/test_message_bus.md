# test_message_bus.py
**Path:** `/home/gm/_rag_system_pro/tests/test_message_bus.py`
**Functions:** 4 | **Classes:** 0
**Chunks:** 4

---

## Imports

- `agent_framework.message_bus.AgentMessage`
- `agent_framework.message_bus.MessageBus`
- `agent_framework.message_bus.MessageType`
- `asyncio`
- `pytest`

## Functions

### `test_message_publish_subscribe()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_message_bus.py` |
| **Line** | 8–27 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_message_publish_subscribe():
```

**Calls:** `get()`, `subscribe()`, `publish()`, `AgentMessage()`, `MessageBus()`, `wait_for()`

**Imports:** `asyncio`, `pytest`, `agent_framework.message_bus.AgentMessage`, `agent_framework.message_bus.MessageBus`, `agent_framework.message_bus.MessageType`


### `test_self_publish_ignored()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_message_bus.py` |
| **Line** | 30–43 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_self_publish_ignored():
```

**Calls:** `empty()`, `subscribe()`, `publish()`, `AgentMessage()`, `MessageBus()`

**Imports:** `asyncio`, `pytest`, `agent_framework.message_bus.AgentMessage`, `agent_framework.message_bus.MessageBus`, `agent_framework.message_bus.MessageType`


### `test_append_only_log()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_message_bus.py` |
| **Line** | 46–57 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_append_only_log():
```

**Calls:** `publish()`, `AgentMessage()`, `MessageBus()`, `len()`, `get_full_history()`

**Imports:** `asyncio`, `pytest`, `agent_framework.message_bus.AgentMessage`, `agent_framework.message_bus.MessageBus`, `agent_framework.message_bus.MessageType`


### `test_context_window_pruning()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_message_bus.py` |
| **Line** | 60–88 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
async def test_context_window_pruning():
```

**Calls:** `publish()`, `AgentMessage()`, `MessageBus()`, `len()`, `range()`, `get_full_history()`

**Imports:** `asyncio`, `pytest`, `agent_framework.message_bus.AgentMessage`, `agent_framework.message_bus.MessageBus`, `agent_framework.message_bus.MessageType`

