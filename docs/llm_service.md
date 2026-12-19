# llm_service.py
**Path:** `/home/gm/_rag_system_pro/llm_service.py`
**Functions:** 1 | **Classes:** 9
**Chunks:** 34

---

## Imports

- `abc.ABC`
- `abc.abstractmethod`
- `asyncio`
- `collections.abc.AsyncIterator`
- `dataclasses.dataclass`
- `enum.Enum`
- `graph_manager.Neo4jManager`
- `httpx`
- `json`
- `llama_cpp.Llama`
- `logging`
- `observability.tracing.get_tracer`
- `os`
- `re`
- `resilience.circuit_breaker.CircuitBreaker`
- `resilience.circuit_breaker.CircuitBreakerOpenException`
- `resilience.circuit_breaker.CircuitState`
- `tenacity.retry`
- `tenacity.retry_if_exception_type`
- `tenacity.stop_after_attempt`
- `tenacity.wait_exponential`
- `threading`
- `time`
- `typing.Any`

## Functions

### `_get_tracer()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 46–55 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `generate()`, `generate_rag()` |

**Signature:**
```python
def _get_tracer():
```

**Calls:** `type()`, `get_tracer()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `AnthropicProvider`

Anthropic Claude saglayici.

**Methods:** 3

### `AnthropicProvider.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 404–412 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, api_key: str | None = None, model: str | None = None) -> None:
```

**Calls:** `getenv()`, `Client()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `AnthropicProvider.generate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 414–445 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `run_multi_turn()`, `_generate_raw()`, `health()`, `_llm_variations()`, `_llm_decompose()`, `_hyde_document()`, `_generate_hyde_narrative()`, `test_llm_service_tenacity_retry()` |

**Signature:**
```python
def generate(
```

**Calls:** `post()`, `raise_for_status()`, `get()`, `LLMResponse()`, `time()`, `RuntimeError()`, `json()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `AnthropicProvider.generate_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 447–483 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `run_stream()`, `generate_stream()` |

**Signature:**
```python
async def generate_stream(
```

**Calls:** `loads()`, `raise_for_status()`, `get()`, `aiter_lines()`, `AsyncClient()`, `stream()`, `startswith()`, `RuntimeError()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `BaseLLMProvider`

Abstract LLM saglayici.

**Methods:** 2

### `BaseLLMProvider.generate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 188–195 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run_multi_turn()`, `_generate_raw()`, `health()`, `_llm_variations()`, `_llm_decompose()`, `_hyde_document()`, `_generate_hyde_narrative()`, `test_llm_service_tenacity_retry()` |

**Signature:**
```python
def generate(
```

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `BaseLLMProvider.generate_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 198–205 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `run_stream()`, `generate_stream()` |

**Signature:**
```python
async def generate_stream(
```

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `CircuitState`

Circuit breaker durum makinesi.

**Methods:** 0

## Class: `LLMResponse`

LLM yanıtı.

**Methods:** 0

## Class: `LLMService`

Ana LLM servisi; saglayici secimi ve prompt template yonetimi.

Kullanim:
    llm = LLMService()  # Ollama varsayilan
    llm = LLMService(provider="openai")  # OpenAI API

    # RAG yanıtı
    response = llm.generate_rag(query, context_chunks)

    # Streaming
    async for chunk in llm.generate_stream("..."):
        print(chunk, end="")

**Methods:** 9

### `LLMService.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 605–613 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, provider: str | None = None) -> None:
```

**Calls:** `_create_provider()`, `getenv()`, `CircuitBreaker()`, `lower()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService._create_provider()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 615–625 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `__init__()` |

**Signature:**
```python
def _create_provider(self) -> BaseLLMProvider:
```

**Calls:** `OllamaProvider()`, `ValueError()`, `LlamaCppProvider()`, `OpenAIProvider()`, `AnthropicProvider()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService._generate_raw()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 627–640 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_generate_with_retry()` |

**Signature:**
```python
def _generate_raw(
```

Ham LLM cagrisi — retry tarafindan sarilir.

**Calls:** `generate()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService._generate_with_retry()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 648–664 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `generate()`, `generate_rag()` |

**Signature:**
```python
def _generate_with_retry(
```

Retry'li LLM cagrisi — circuit breaker ile korunur.

**Calls:** `str()`, `RuntimeError()`, `retry()`, `stop_after_attempt()`, `wait_exponential()`, `call()`, `retry_if_exception_type()`, `_generate_raw()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService.generate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 666–718 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `run_multi_turn()`, `_generate_raw()`, `health()`, `_llm_variations()`, `_llm_decompose()`, `_hyde_document()`, `_generate_hyde_narrative()`, `test_llm_service_tenacity_retry()` |

**Signature:**
```python
def generate(
```

LLM yanıtı uret (retry + circuit breaker korumali).

(P2-6.2) Retry: 3 deneme, exponential backoff (1-2-4sn).
(P2-6.3) Circuit breaker: 3 ardisik hata sonrasi OPEN.

Args:
    prompt: Kullanici sorgusu.
    template: "rag", "legal_expert", "summarize".
    temperature: 0.0-1.0; düsük = tutarli, yüksek = yaratıcı.
    max_tokens: Maksimum yanıt uzunlugu.

Returns:
    LLMResponse: Yanit + metrikler.

Raises:
    RuntimeError: Circuit breaker OPEN veya tum denemeler basarisiz.

**Calls:** `hasattr()`, `start_as_current_span()`, `get()`, `_generate_with_retry()`, `set_attribute()`, `record_exception()`, `_get_tracer()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService.generate_rag()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 720–847 |
| **Type** | method |
| **Complexity** | 19 ⚠️ |
| **Called by** | `run()`, `search_rag()` |

**Signature:**
```python
def generate_rag(
```

RAG yanıtı uret: context + query → LLM.
Fallback: chunk skorlari dusukse genel hukuk bilgisiyle yanitlar.

**Calls:** `hasattr()`, `join()`, `get()`, `getLogger()`, `append()`, `Neo4jManager()`, `str()`, `len()`, `_strip_think()`, `debug()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService.generate_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 849–897 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `run_stream()`, `generate_stream()` |

**Signature:**
```python
async def generate_stream(
```

Streaming LLM yanıtı (circuit breaker korumalı).

Args:
    prompt: Kullanici sorgusu (template user_prefix/suffix eklenmez,
            eger onceden formatlanmamis ise template ile sarilir).
    template: Prompt template adi.
    system: Ozel system prompt (verilmezse template'in system'i kullanilir).

**Calls:** `get()`, `check_state()`, `error()`, `generate_stream()`, `startswith()`, `record_success()`, `record_failure()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService.list_templates()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 899–901 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def list_templates(self) -> list[str]:
```

Mevcut prompt template'lerini listele.

**Calls:** `keys()`, `list()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LLMService.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 903–918 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

LLM saglayici saglik kontrolu.

**Calls:** `str()`, `generate()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `LlamaCppProvider`

llama-cpp-python ile yerel GGUF model (TurkishLawLM Q6_K).

**Methods:** 4

### `LlamaCppProvider.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 493–506 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `getenv()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LlamaCppProvider._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 508–523 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self):
```

**Calls:** `info()`, `Llama()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LlamaCppProvider.generate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 525–557 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `run_multi_turn()`, `_generate_raw()`, `health()`, `_llm_variations()`, `_llm_decompose()`, `_hyde_document()`, `_generate_hyde_narrative()`, `test_llm_service_tenacity_retry()` |

**Signature:**
```python
def generate(
```

**Calls:** `get()`, `LLMResponse()`, `_load()`, `time()`, `basename()`, `strip()`, `_model()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `LlamaCppProvider.generate_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 559–583 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `run_stream()`, `generate_stream()` |

**Signature:**
```python
async def generate_stream(
```

**Calls:** `get()`, `_load()`, `get_event_loop()`, `run_in_executor()`, `_model()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `OllamaProvider`

Ollama local LLM saglayici.

**Methods:** 3

### `OllamaProvider.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 215–222 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `getenv()`, `Client()`, `rstrip()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `OllamaProvider.generate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 224–261 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `run_multi_turn()`, `_generate_raw()`, `health()`, `_llm_variations()`, `_llm_decompose()`, `_hyde_document()`, `_generate_hyde_narrative()`, `test_llm_service_tenacity_retry()` |

**Signature:**
```python
def generate(
```

**Calls:** `post()`, `raise_for_status()`, `get()`, `LLMResponse()`, `time()`, `RuntimeError()`, `json()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `OllamaProvider.generate_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 263–301 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `run_stream()`, `generate_stream()` |

**Signature:**
```python
async def generate_stream(
```

**Calls:** `loads()`, `raise_for_status()`, `get()`, `aiter_lines()`, `AsyncClient()`, `stream()`, `RuntimeError()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `OpenAIProvider`

OpenAI API saglayici.

**Methods:** 3

### `OpenAIProvider.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 311–318 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, api_key: str | None = None, model: str | None = None) -> None:
```

**Calls:** `getenv()`, `Client()`, `rstrip()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `OpenAIProvider.generate()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 320–354 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `run_multi_turn()`, `_generate_raw()`, `health()`, `_llm_variations()`, `_llm_decompose()`, `_hyde_document()`, `_generate_hyde_narrative()`, `test_llm_service_tenacity_retry()` |

**Signature:**
```python
def generate(
```

**Calls:** `raise_for_status()`, `post()`, `min()`, `get()`, `LLMResponse()`, `time()`, `RuntimeError()`, `append()`, `json()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


### `OpenAIProvider.generate_stream()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/llm_service.py` |
| **Line** | 356–394 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `run_stream()`, `generate_stream()` |

**Signature:**
```python
async def generate_stream(
```

**Calls:** `loads()`, `raise_for_status()`, `min()`, `get()`, `aiter_lines()`, `AsyncClient()`, `stream()`, `startswith()`, `RuntimeError()`, `append()`

**Imports:** `json`, `logging`, `os`, `threading`, `time`, `abc.ABC`, `abc.abstractmethod`, `collections.abc.AsyncIterator`


## Class: `PromptTemplate`

Prompt template.

**Methods:** 0
