# tool_registry.py
**Path:** `/home/gm/_rag_system_pro/agent_framework/tool_registry.py`
**Functions:** 0 | **Classes:** 6
**Chunks:** 16

---

## Imports

- `asyncio`
- `collections.abc.Callable`
- `inspect`
- `json`
- `json_repair.repair_json`
- `logging`
- `pydantic.BaseModel`
- `pydantic.ValidationError`
- `typing.Any`

## Class: `BaseTool`

Base definition for a tool.

**Methods:** 1

### `BaseTool.execute()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 45–63 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_check_postgresql()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `_count_docs()`, `record_search()`, `_get_popular_suggestions()` |

**Signature:**
```python
async def execute(self, **kwargs) -> Any:
```

Executes the tool with given kwargs, enforcing timeout.

**Calls:** `str()`, `to_thread()`, `error()`, `iscoroutinefunction()`, `ToolTimeoutError()`, `wait_for()`, `_run()`, `debug()`, `func()`, `ToolExecutionError()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


## Class: `ToolExecutionError`

Raised when a tool fails to execute.

**Methods:** 1

### `ToolExecutionError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 15–16 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, message: str = "Aracta calistirma hatasi olustu"):
```

**Calls:** `super()`, `__init__()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


## Class: `ToolNotFoundError`

Raised when an agent attempts to call a non-existent tool.

**Methods:** 1

### `ToolNotFoundError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 30–31 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, message: str = "Istenen arac bulunamadi"):
```

**Calls:** `super()`, `__init__()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


## Class: `ToolRegistry`

Manages agent tools, schema validation, and execution.

**Methods:** 5

### `ToolRegistry.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 69–71 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, namespace: str = "global"):
```

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


### `ToolRegistry.register()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 73–78 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `register_all_documents()`, `test_register_and_get()`, `test_unregister()`, `test_get_active_connectors()`, `test_list_sources()`, `registry()`, `create_document()` |

**Signature:**
```python
def register(self, tool: BaseTool):
```

Register a new tool.

**Calls:** `info()`, `warning()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


### `ToolRegistry.get_tool()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 80–84 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `execute_tool_from_llm()` |

**Signature:**
```python
def get_tool(self, name: str) -> BaseTool:
```

Retrieve a tool by name.

**Calls:** `ToolNotFoundError()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


### `ToolRegistry.list_tools()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 86–95 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def list_tools(self) -> list[dict[str, Any]]:
```

Return a list of tool schemas for LLM prompts.

**Calls:** `values()`, `schema()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


### `ToolRegistry.execute_tool_from_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 97–129 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `test_tool_execution()`, `test_json_repair()`, `test_schema_validation()`, `test_tool_timeout()`, `test_tool_not_found()` |

**Signature:**
```python
async def execute_tool_from_llm(self, tool_name: str, raw_json_args: str) -> Any:
```

Parses LLM output, repairs JSON if broken, validates schema, and executes.
This is critical for local models like llama-server which may output malformed JSON.

**Calls:** `ToolSchemaError()`, `loads()`, `execute()`, `str()`, `get_tool()`, `repair_json()`, `error()`, `args_schema()`, `dict()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


## Class: `ToolSchemaError`

Raised when the input doesn't match the tool's schema.

**Methods:** 1

### `ToolSchemaError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 20–21 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, message: str = "Arac girdi semasi gecersiz"):
```

**Calls:** `super()`, `__init__()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`


## Class: `ToolTimeoutError`

Raised when a tool execution exceeds its timeout.

**Methods:** 1

### `ToolTimeoutError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tool_registry.py` |
| **Line** | 25–26 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, message: str = "Arac calistirma suresi asildi (timeout)"):
```

**Calls:** `super()`, `__init__()`

**Imports:** `asyncio`, `inspect`, `json`, `logging`, `collections.abc.Callable`, `typing.Any`, `json_repair.repair_json`, `pydantic.BaseModel`

