# search_tool.py
**Path:** `/home/gm/_rag_system_pro/agent_framework/tools/search_tool.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 2

---

## Imports

- `agent_framework.tool_registry.BaseTool`
- `dataclasses`
- `hybrid_search.HybridSearchEngine`
- `pydantic.BaseModel`
- `pydantic.Field`
- `typing.Any`

## Functions

### `create_search_tool()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tools/search_tool.py` |
| **Line** | 16–35 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def create_search_tool() -> BaseTool:
```

**Calls:** `asdict()`, `min()`, `BaseTool()`, `search()`, `HybridSearchEngine()`

**Imports:** `typing.Any`, `agent_framework.tool_registry.BaseTool`, `hybrid_search.HybridSearchEngine`, `pydantic.BaseModel`, `pydantic.Field`, `dataclasses`


## Class: `SearchArgs`

**Methods:** 0
