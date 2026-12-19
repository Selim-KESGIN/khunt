# message_bus.py
**Path:** `/home/gm/_rag_system_pro/agent_framework/message_bus.py`
**Functions:** 0 | **Classes:** 3
**Chunks:** 10

---

## Imports

- `asyncio`
- `enum.Enum`
- `logging`
- `pydantic.BaseModel`
- `pydantic.Field`
- `time`
- `typing.Any`

## Class: `AgentMessage`

Immutable message structure for the bus.

**Methods:** 0

## Class: `MessageBus`

Async message queue and append-only shared memory for agents.

**Methods:** 7

### `MessageBus.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 33–38 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, token_threshold: int = 6000):
```

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


### `MessageBus.subscribe()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 40–45 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_message_publish_subscribe()`, `test_self_publish_ignored()` |

**Signature:**
```python
def subscribe(self, agent_id: str) -> asyncio.Queue:
```

Subscribe an agent to the message bus.

**Calls:** `debug()`, `Queue()`

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


### `MessageBus.unsubscribe()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 47–51 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def unsubscribe(self, agent_id: str):
```

Unsubscribe an agent.

**Calls:** `debug()`

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


### `MessageBus.publish()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 53–75 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_message_publish_subscribe()`, `test_self_publish_ignored()`, `test_append_only_log()`, `test_context_window_pruning()` |

**Signature:**
```python
async def publish(self, message: AgentMessage):
```

Publish a message to all subscribers and append to memory.

**Calls:** `str()`, `info()`, `int()`, `items()`, `_trigger_summarization()`, `len()`, `split()`, `append()`, `put()`, `warning()`

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


### `MessageBus._trigger_summarization()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 77–98 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `publish()` |

**Signature:**
```python
async def _trigger_summarization(self):
```

Compresses older messages to free up context window.
In a full implementation, this would call an LLM to summarize the 
oldest N messages into a single 'STATE_UPDATE' message.

**Calls:** `str()`, `info()`, `sum()`, `int()`, `len()`, `split()`, `max()`

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


### `MessageBus.get_full_history()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 100–102 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_append_only_log()`, `test_context_window_pruning()` |

**Signature:**
```python
def get_full_history(self) -> list[AgentMessage]:
```

Return a copy of the full append-only memory log.

**Calls:** `list()`

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


### `MessageBus.get_messages_by_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/message_bus.py` |
| **Line** | 104–105 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def get_messages_by_type(self, msg_type: MessageType) -> list[AgentMessage]:
```

**Imports:** `asyncio`, `logging`, `time`, `enum.Enum`, `typing.Any`, `pydantic.BaseModel`, `pydantic.Field`


## Class: `MessageType`

**Methods:** 0
