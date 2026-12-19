# rag_chain.py
**Path:** `/home/gm/_rag_system_pro/rag_chain.py`
**Functions:** 1 | **Classes:** 3
**Chunks:** 9

---

## Imports

- `collections.abc.AsyncIterator`
- `dataclasses.dataclass`
- `dataclasses.field`
- `evaluation.citation_checker.CitationChecker`
- `hybrid_search.ClarificationNeeded`
- `hybrid_search.detect_query_type`
- `llm_service.LLMService`
- `llm_service.TEMPLATES`
- `logging`
- `memory.hallucination_guard.HallucinationGuard`
- `observability.langfuse_tracer.langfuse_tracer`
- `reflex_ui.backend.RAGBackend`
- `time`
- `typing.Any`

## Functions

### `_get_attr()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/rag_chain.py` |
| **Line** | 31–35 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `run()`, `run_stream()`, `run_multi_turn()` |

**Signature:**
```python
def _get_attr(obj, key: str, default: Any = "") -> Any:
```

Get attribute from dict or dataclass uniformly.

**Calls:** `isinstance()`, `getattr()`, `get()`

**Imports:** `logging`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `llm_service.TEMPLATES`, `llm_service.LLMService`


## Class: `RAGChain`

Retrieve -> Generate RAG pipeline.

Pipeline:
    1. Hybrid search ile ilgili chunk'lari bul
    2. Chunk'lari context'e donustur (8K pencere yonetimi)
    3. LLM'e soru + context gonder
    4. Kaynaklandirilmis yanıt dondur

Performance:
    ~2-5 sn (arama + LLM).

**Methods:** 5

### `RAGChain.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/rag_chain.py` |
| **Line** | 99–115 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

RAGChain baslat.

Args:
    llm_service: LLMService instance; None ise yeni olustur.
    backend: RAGBackend instance; None ise yeni olustur.

**Calls:** `RAGBackend()`, `LLMService()`

**Imports:** `logging`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `llm_service.TEMPLATES`, `llm_service.LLMService`


### `RAGChain.run()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/rag_chain.py` |
| **Line** | 117–279 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |
| **Called by** | `handle_ingest()`, `main()`, `run_shadow_index()`, `_encode_single()`, `run()`, `setup_schema()`, `execute_write()`, `execute_read()` |

**Signature:**
```python
def run(
```

RAG pipeline calistir: retrieve -> generate.

Args:
    query: Kullanici sorusu.
    doc_types: Filtrelenecek dokuman tipleri.
    top_k: Kaç chunk retrieve edilecek.
    temperature: LLM yaratıcılık seviyesi.

Returns:
    RAGResult: Yanıt + kaynaklar.

Raises:
    RuntimeError: LLM saglayici ulasilamazsa.

**Calls:** `CitationChecker()`, `hasattr()`, `generate_rag()`, `float()`, `RAGResult()`, `_get_attr()`, `search()`, `detect_query_type()`, `append()`, `HallucinationGuard()`

**Imports:** `logging`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `llm_service.TEMPLATES`, `llm_service.LLMService`


### `RAGChain.run_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/rag_chain.py` |
| **Line** | 281–363 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |
| **Called by** | `rag_stream_endpoint()` |

**Signature:**
```python
async def run_stream(
```

Streaming RAG: retrieve -> stream generate.

Yields:
    str: LLM yanıt chunk'lari (gerçek-zamanli).

Note:
    Ilk yield bos string degil; LLM yanıt basladikca chunk'lar gelir.
    Kaynaklar yanıt sonunda ayri olarak saglanir.

**Calls:** `type()`, `hasattr()`, `join()`, `get()`, `values()`, `format()`, `getattr()`, `max()`, `time()`, `isinstance()`

**Imports:** `logging`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `llm_service.TEMPLATES`, `llm_service.LLMService`


### `RAGChain.run_multi_turn()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/rag_chain.py` |
| **Line** | 365–469 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `rag_chat_endpoint()` |

**Signature:**
```python
def run_multi_turn(
```

Multi-turn RAG: soru + bellek baglami -> retrieve -> generate.

Onceki soru-cevap ciftlerini LLM prompt'una ekleyerek
baglami korur.

Args:
    query: Yeni kullanici sorusu.
    memory: ConversationMemory instance.
    doc_types, top_k, temperature: Ayni.

Returns:
    RAGResult: Yanit + kaynaklar.

**Calls:** `hasattr()`, `join()`, `get()`, `RAGResult()`, `_get_attr()`, `search()`, `append()`, `HallucinationGuard()`, `str()`, `error()`

**Imports:** `logging`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `llm_service.TEMPLATES`, `llm_service.LLMService`


### `RAGChain.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/rag_chain.py` |
| **Line** | 471–477 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

RAG chain saglik kontrolu.

**Calls:** `health()`

**Imports:** `logging`, `time`, `collections.abc.AsyncIterator`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `llm_service.TEMPLATES`, `llm_service.LLMService`


## Class: `RAGResult`

RAG pipeline sonucu.

**Methods:** 0

## Class: `RAGSource`

RAG yanıtındaki tek bir kaynak.

**Methods:** 0
