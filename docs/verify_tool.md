# verify_tool.py
**Path:** `/home/gm/_rag_system_pro/agent_framework/tools/verify_tool.py`
**Functions:** 1 | **Classes:** 1
**Chunks:** 2

---

## Imports

- `agent_framework.tool_registry.BaseTool`
- `llm_service.LLMService`
- `pydantic.BaseModel`
- `pydantic.Field`

## Functions

### `create_verify_tool()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/agent_framework/tools/verify_tool.py` |
| **Line** | 10–34 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def create_verify_tool() -> BaseTool:
```

**Calls:** `BaseTool()`, `generate()`, `strip()`, `LLMService()`

**Imports:** `agent_framework.tool_registry.BaseTool`, `llm_service.LLMService`, `pydantic.BaseModel`, `pydantic.Field`


## Class: `VerifyArgs`

**Methods:** 0
