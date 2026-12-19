# hallucination_guard.py
**Path:** `/home/gm/_rag_system_pro/memory/hallucination_guard.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `llm_service.LLMService`
- `logging`
- `re`
- `typing.Any`

## Class: `HallucinationGuard`

Bellek islemlerinde halusinasyon tespiti ve bloklamasi yapar.

**Methods:** 5

### `HallucinationGuard.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/hallucination_guard.py` |
| **Line** | 15–20 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, faithfulness_threshold: float = 0.7) -> None:
```

Args:
    faithfulness_threshold: RAGAS bagliligi skoru bu degerin altindaysa yazma engellenir.

**Imports:** `logging`, `typing.Any`, `re`, `llm_service.LLMService`, `llm_service.LLMService`


### `HallucinationGuard.check_read_hallucination()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/hallucination_guard.py` |
| **Line** | 22–59 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_read_guard_entailment()`, `test_read_guard_contradiction()`, `test_full_memory_pipeline()` |

**Signature:**
```python
def check_read_hallucination(self, fact_text: str, source_context: str) -> bool:
```

Okunan bilginin orijinal kaynakla celisip celismedigini (Entailment) kontrol eder.

Returns:
    bool: Guvenli ise True, celiski varsa (Halusinasyon) False.

**Calls:** `str()`, `hasattr()`, `error()`, `generate()`, `upper()`, `LLMService()`, `strip()`, `warning()`

**Imports:** `logging`, `typing.Any`, `re`, `llm_service.LLMService`, `llm_service.LLMService`


### `HallucinationGuard.check_write_hallucination()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/hallucination_guard.py` |
| **Line** | 61–76 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `test_write_guard()`, `test_full_memory_pipeline()` |

**Signature:**
```python
def check_write_hallucination(self, faithfulness_score: float, trace_id: str = "") -> tuple[bool, str | None]:
```

Yazilacak bilginin guvenilirlik skorunu kontrol eder.

Args:
    faithfulness_score: RAGAS veya LLM uretimli baglilik skoru.
    trace_id: Agent zincirindeki izleme kimligi (Contamination onleme icin).
    
Returns:
    Tuple[bool, str]: (Yazilabilir_mi, Kullanici_Uyarisi)

**Calls:** `warning()`

**Imports:** `logging`, `typing.Any`, `re`, `llm_service.LLMService`, `llm_service.LLMService`


### `HallucinationGuard.check_rag_response()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/hallucination_guard.py` |
| **Line** | 78–175 |
| **Type** | method |
| **Complexity** | 19 ⚠️ |

**Signature:**
```python
def check_rag_response(
```

RAG yanitini kaynaklara karsi tek seferde dogrula.

Her cumle icin ayri LLM cagrisi YERINE:
1. Hizli keyword overlap ile supheli cumleleri tespit et
2. SADECE supheli cumleler icin TEK bir toplu LLM entailment yap

Args:
    llm_response: LLM yanit metni.
    sources: Kaynak metinler (liste).
    max_checks: En fazla kac cumle kontrol edilecek.
    
Returns:
    (is_safe, cleaned_response)

**Calls:** `str()`, `hasattr()`, `join()`, `add()`, `sum()`, `LLMService()`, `generate()`, `isalpha()`, `upper()`, `len()`

**Imports:** `logging`, `typing.Any`, `re`, `llm_service.LLMService`, `llm_service.LLMService`


### `HallucinationGuard.propagate_trace()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/memory/hallucination_guard.py` |
| **Line** | 177–180 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_trace_propagation()` |

**Signature:**
```python
def propagate_trace(self, memory_entry: dict[str, Any], trace_id: str) -> dict[str, Any]:
```

Agent'lar arasinda halusinasyon bulasmamasi icin trace_id'yi pakete ekler.

**Imports:** `logging`, `typing.Any`, `re`, `llm_service.LLMService`, `llm_service.LLMService`

