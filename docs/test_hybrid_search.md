# test_hybrid_search.py
**Path:** `/home/gm/_rag_system_pro/tests/test_hybrid_search.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 9

---

## Imports

- `hybrid_search.HybridSearchEngine`
- `interfaces.MockEmbedder`
- `os`
- `pytest`
- `sys`
- `unittest.mock.MagicMock`

## Class: `TestHybridSearch`

Hibrit arama test sinifi.

**Methods:** 8

### `TestHybridSearch.test_rrf_score_calculation()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 34–55 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rrf_score_calculation(self) -> None:
```

RRF skor hesaplamasi dogru olmali.

RRF formula: 1 / (k + rank), k=60

Raises:
    AssertionError: Skor hesaplamasi yanlissa.

**Calls:** `abs()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_rrf_fusion_order()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 57–91 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rrf_fusion_order(self) -> None:
```

RRF birlestirme sirali sonuc vermeli.

Raises:
    AssertionError: Siralama yanlissa.

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_search_with_mock()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 93–135 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_with_mock(
```

Mock ile arama calismali.

Args:
    mock_embedder: MockEmbedder fixture.
    mock_qdrant: MagicMock QdrantManager fixture.

Raises:
    AssertionError: Arama basarisiz olursa.

**Calls:** `close()`, `MagicMock()`, `isinstance()`, `search()`, `HybridSearchEngine()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_empty_results()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 137–162 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_empty_results(self) -> None:
```

Bos sonuc durumunda hata olmamali.

Raises:
    AssertionError: Hata firlatilirsa.

**Calls:** `close()`, `unload()`, `MagicMock()`, `fail()`, `search()`, `isinstance()`, `MockEmbedder()`, `HybridSearchEngine()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_score_normalization()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 164–183 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_score_normalization(self) -> None:
```

Skorlar 0-1 araliginda normalize edilmeli.

Raises:
    AssertionError: Skorlar gecersiz araliktaysa.

**Calls:** `max()`, `min()`, `all()`, `index()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_format_for_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 185–206 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_format_for_llm(self) -> None:
```

LLM context formati dogru olmali.

Raises:
    AssertionError: Format yanlissa.

**Calls:** `isinstance()`, `MagicMock()`, `format_for_llm()`, `len()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_rerank_sorting()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 208–228 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rerank_sorting(self) -> None:
```

Rerank sonuclari skora gore sirali olmali.

Raises:
    AssertionError: Siralama yanlissa.

**Calls:** `sorted()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`


### `TestHybridSearch.test_search_result_attributes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_hybrid_search.py` |
| **Line** | 230–258 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_search_result_attributes(self) -> None:
```

Arama sonucu gerekli alanlari icermeli.

Raises:
    AssertionError: Eksik alan varsa.

**Calls:** `MagicMock()`, `hasattr()`

**Imports:** `os`, `sys`, `unittest.mock.MagicMock`, `pytest`, `hybrid_search.HybridSearchEngine`, `unittest.mock.MagicMock`, `hybrid_search.HybridSearchEngine`, `interfaces.MockEmbedder`

