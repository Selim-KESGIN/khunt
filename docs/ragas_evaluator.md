# ragas_evaluator.py
**Path:** `/home/gm/_rag_system_pro/evaluation/ragas_evaluator.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 3

---

## Imports

- `asyncio`
- `logging`

## Class: `RagasEvaluator`

Asenkron olarak RAGAS metriklerini hesaplayan sınıf.

**Methods:** 2

### `RagasEvaluator.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/ragas_evaluator.py` |
| **Line** | 19–22 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, api_endpoint: str | None = None, model_name: str = "gpt-4o") -> None:
```

RagasEvaluator'i degerlendirme ayarlariyla baslatir.

**Imports:** `asyncio`, `logging`


### `RagasEvaluator.evaluate_async()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/evaluation/ragas_evaluator.py` |
| **Line** | 24–56 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `rag_chat_endpoint()`, `rag_endpoint()` |

**Signature:**
```python
async def evaluate_async(self, query: str, answer: str, contexts: list[str]) -> dict[str, float]:
```

Soru, Cevap ve Context üzerinden RAGAS metriklerini hesaplar.

Args:
    query: Kullanıcı sorgusu
    answer: LLM tarafından üretilen yanıt
    contexts: Çıkarılan belgelerin metinleri
    
Returns:
    Dict[str, float]: Metrik skorları (0.0 - 1.0 arası)

**Calls:** `sleep()`, `info()`

**Imports:** `asyncio`, `logging`

