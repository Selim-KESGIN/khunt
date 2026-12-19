# test_tool_registry.py
**Path:** `/home/gm/_rag_system_pro/tests/test_tool_registry.py`
**Functions:** 8 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `agent_framework.tool_registry.BaseTool`
- `agent_framework.tool_registry.ToolNotFoundError`
- `agent_framework.tool_registry.ToolRegistry`
- `agent_framework.tool_registry.ToolSchemaError`
- `asyncio`
- `pydantic.BaseModel`
- `pydantic.Field`
- `pytest`

## Functions

### `dummy_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 13–14 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def dummy_search(query: str, k: int):
```

**Calls:** `range()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `slow_func()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 16–18 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def slow_func(query: str, k: int):
```

**Calls:** `sleep()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `registry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 21–41 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def registry():
```

**Calls:** `BaseTool()`, `register()`, `ToolRegistry()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `test_tool_execution()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 44–48 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_tool_execution(registry):
```

**Calls:** `len()`, `execute_tool_from_llm()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `test_json_repair()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 51–55 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_json_repair(registry):
```

**Calls:** `len()`, `execute_tool_from_llm()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `test_schema_validation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 58–65 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_schema_validation(registry):
```

**Calls:** `execute_tool_from_llm()`, `raises()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `test_tool_timeout()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 68–72 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_tool_timeout(registry):
```

**Calls:** `execute_tool_from_llm()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


### `test_tool_not_found()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_tool_registry.py` |
| **Line** | 75–77 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
async def test_tool_not_found(registry):
```

**Calls:** `execute_tool_from_llm()`, `raises()`

**Imports:** `asyncio`, `pytest`, `agent_framework.tool_registry.BaseTool`, `agent_framework.tool_registry.ToolNotFoundError`, `agent_framework.tool_registry.ToolRegistry`, `agent_framework.tool_registry.ToolSchemaError`, `pydantic.BaseModel`, `pydantic.Field`


## Class: `DummyArgs`

**Methods:** 0
