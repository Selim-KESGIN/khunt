# agent_eval.py
**Path:** `/home/gm/_rag_system_pro/evaluation/agent_eval.py`
**Functions:** 0 | **Classes:** 2
**Chunks:** 4

---

## Imports

- `agents.pipeline.LegalRAGPipeline`
- `asyncio`
- `logging`
- `pydantic.BaseModel`
- `typing.Any`

## Class: `AgentEvaluator`

Agent pipeline'i icin metrik toplayan test sinifi.

**Methods:** 2

### `AgentEvaluator.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/agent_eval.py` |
| **Line** | 17–18 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Calls:** `LegalRAGPipeline()`

**Imports:** `asyncio`, `logging`, `typing.Any`, `agents.pipeline.LegalRAGPipeline`, `pydantic.BaseModel`


### `AgentEvaluator.run_evaluation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/agent_eval.py` |
| **Line** | 20–55 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
async def run_evaluation(self, dataset: EvalDataset) -> dict[str, Any]:
```

**Calls:** `run()`, `sum()`, `max()`, `append()`, `len()`, `lower()`, `enumerate()`, `info()`

**Imports:** `asyncio`, `logging`, `typing.Any`, `agents.pipeline.LegalRAGPipeline`, `pydantic.BaseModel`


## Class: `EvalDataset`

**Methods:** 0
