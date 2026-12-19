# test_llm_service.py
**Path:** `/home/gm/_rag_system_pro/tests/test_llm_service.py`
**Functions:** 5 | **Classes:** 2
**Chunks:** 7

---

## Imports

- `dataclasses.dataclass`
- `dataclasses.field`

## Functions

### `test_llm_response_creation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_llm_service.py` |
| **Line** | 26–35 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_llm_response_creation():
```

LLMResponse alanlari dogru tipte.

**Calls:** `LLMResponse()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_prompt_template_system_not_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_llm_service.py` |
| **Line** | 38–46 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_prompt_template_system_not_empty():
```

System prompt'u bos degil.

**Calls:** `PromptTemplate()`, `len()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_rag_template_has_context_placeholder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_llm_service.py` |
| **Line** | 49–55 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_template_has_context_placeholder():
```

RAG template'i {context} placeholder'i icerir.

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_legal_expert_system_prompt_has_citations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_llm_service.py` |
| **Line** | 58–61 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_legal_expert_system_prompt_has_citations():
```

Legal expert prompt atif belirtmesi icerir.

**Calls:** `lower()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_llm_response_with_citations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_llm_service.py` |
| **Line** | 64–71 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_llm_response_with_citations():
```

RAG yanıti kaynak atiflari icerir.

**Calls:** `LLMResponse()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


## Class: `LLMResponse`

**Methods:** 0

## Class: `PromptTemplate`

**Methods:** 0
