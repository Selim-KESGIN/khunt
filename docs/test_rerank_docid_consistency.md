# test_rerank_docid_consistency.py
**Path:** `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py`
**Functions:** 0 | **Classes:** 6
**Chunks:** 13

---

## Imports

- `ast`
- `dataclasses.dataclass`
- `os`
- `sys`
- `typing.Any`
- `unittest`

## Class: `TestChunkToPayloadTextIntegrity`

Test 1: _chunk_to_payload tam metni korur.

**Methods:** 1

### `TestChunkToPayloadTextIntegrity.test_payload_contains_full_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 67–108 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |

**Signature:**
```python
def test_payload_contains_full_text(self):
```

_chunk_to_payload 'text_preview' alanina tam metin yazar.

QdrantClient bagimliligi nedeniyle import bypass; source AST ile
_chunk_to_payload metodunun 'text_preview' = full_text atadigini
dogrular.

**Calls:** `read()`, `join()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `split()`, `parse()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`


## Class: `TestRerankDocIdConsistency`

Test 4: Rerank sonrasi doc_id tutarliligi.

**Methods:** 1

### `TestRerankDocIdConsistency.test_doc_ids_preserved_after_rerank_sort()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 217–236 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_doc_ids_preserved_after_rerank_sort(self):
```

Rerank+sort isleminden sonra doc_id'ler kaybolmaz.

**Calls:** `_MockReranker()`, `assertEqual()`, `rerank()`, `enumerate()`, `sort()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`


## Class: `TestRerankFinalScoreCompleteness`

Test 2: Rerank edilmeyen elemanlar final_score=rrf_score alir.

**Methods:** 1

### `TestRerankFinalScoreCompleteness.test_all_fused_elements_have_final_score()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 114–162 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def test_all_fused_elements_have_final_score(self):
```

fused listesindeki her eleman final_score icerir.

**Calls:** `assertIn()`, `_MockReranker()`, `get()`, `len()`, `assertEqual()`, `range()`, `rerank()`, `enumerate()`, `assertGreater()`, `sort()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`


## Class: `TestSearchResultTextNotEmpty`

Test 3: SearchResult.text bos olamaz.

**Methods:** 2

### `TestSearchResultTextNotEmpty.test_search_result_from_vector_has_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 168–193 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def test_search_result_from_vector_has_text(self):
```

Vector kaynakli sonucta text_preview'dan metin gelir.

**Calls:** `assertEqual()`, `get()`, `assertNotEqual()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`


### `TestSearchResultTextNotEmpty.test_search_result_from_bm25_has_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 195–211 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def test_search_result_from_bm25_has_text(self):
```

BM25 kaynakli sonucta text direkt alan gelir.

**Calls:** `assertEqual()`, `get()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`


## Class: `_MockChunk`

semantic_chunker.Chunk yerine minimal mock.

**Methods:** 1

### `_MockChunk.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 33–49 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

**Calls:** `len()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`


## Class: `_MockReranker`

Cross-Encoder yerine — skorlari dokuman uzunluguna gore ver.

**Methods:** 1

### `_MockReranker.rerank()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_rerank_docid_consistency.py` |
| **Line** | 54–57 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_rerank_fused_results()`, `test_all_fused_elements_have_final_score()`, `test_doc_ids_preserved_after_rerank_sort()` |

**Signature:**
```python
def rerank(self, query: str, docs: list[str]) -> list[float]:
```

**Calls:** `max()`, `round()`, `len()`

**Imports:** `os`, `sys`, `ast`, `unittest`, `dataclasses.dataclass`, `typing.Any`

