# test_rag_chain.py
**Path:** `/home/gm/_rag_system_pro/tests/test_rag_chain.py`
**Functions:** 6 | **Classes:** 2
**Chunks:** 8

---

## Imports

- `dataclasses.dataclass`
- `dataclasses.field`

## Functions

### `test_rag_source_creation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_chain.py` |
| **Line** | 30–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_source_creation():
```

RAGSource dogru alanlarla olusur.

**Calls:** `RAGSource()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_rag_result_creation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_chain.py` |
| **Line** | 42–50 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_result_creation():
```

RAGResult dogru alanlarla olusur.

**Calls:** `RAGResult()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_rag_result_with_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_chain.py` |
| **Line** | 53–63 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_result_with_sources():
```

RAGResult kaynaklarla olusturulabilir.

**Calls:** `len()`, `RAGResult()`, `RAGSource()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_rag_source_default_legal_refs()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_chain.py` |
| **Line** | 66–70 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_source_default_legal_refs():
```

RAGSource varsayilan legal_refs bos liste.

**Calls:** `RAGSource()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_rag_result_source_citations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_chain.py` |
| **Line** | 73–80 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_result_source_citations():
```

Kaynaklar atif icerir.

**Calls:** `RAGSource()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


### `test_rag_answer_with_citations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rag_chain.py` |
| **Line** | 83–89 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_rag_answer_with_citations():
```

RAG yanıti kaynak atiflari icerir.

**Calls:** `RAGResult()`

**Imports:** `dataclasses.dataclass`, `dataclasses.field`


## Class: `RAGResult`

RAG pipeline sonucu.

**Methods:** 0

## Class: `RAGSource`

RAG yanıtındaki tek kaynak.

**Methods:** 0
