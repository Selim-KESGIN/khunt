# test_query_expansion_extended.py
**Path:** `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py`
**Functions:** 2 | **Classes:** 6
**Chunks:** 32

---

## Imports

- `query_expansion.QueryExpansion`
- `unittest.mock.MagicMock`

## Functions

### `expander()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 19–21 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_hyde_with_llm_returns_string()`, `test_hyde_llm_error_returns_empty()` |

**Signature:**
```python
def expander(mock_llm=None):
```

Mock LLM ile QueryExpansion instance.

**Calls:** `QueryExpansion()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `expander_no_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 24–26 |
| **Type** | function |
| **Complexity** | 1  |
| **Called by** | `test_decompose_simple_query_not_complex()`, `test_decompose_with_ve_separator()`, `test_decompose_with_ayrica_separator()`, `test_decompose_with_semicolon_separator()`, `test_decompose_preserves_question_pattern()`, `test_decompose_single_query_no_false_positive()`, `test_decompose_returns_original()`, `test_split_by_ve_returns_two()` |

**Signature:**
```python
def expander_no_llm():
```

LLM'siz QueryExpansion (offline).

**Calls:** `QueryExpansion()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


## Class: `TestDecompose`

QueryExpansion.decompose() testleri.

**Methods:** 7

### `TestDecompose.test_decompose_simple_query_not_complex()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 36–46 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_simple_query_not_complex(self):
```

decompose: basit sorgu is_complex=False doner.

**Calls:** `expander_no_llm()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestDecompose.test_decompose_with_ve_separator()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 48–59 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_with_ve_separator(self):
```

decompose: 've' ile iki sorguya ayirir.

**Calls:** `expander_no_llm()`, `len()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestDecompose.test_decompose_with_ayrica_separator()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 61–70 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_with_ayrica_separator(self):
```

decompose: 'ayrica' ile ayirir.

**Calls:** `expander_no_llm()`, `len()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestDecompose.test_decompose_with_semicolon_separator()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 72–81 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_with_semicolon_separator(self):
```

decompose: ';' ile ayirir.

**Calls:** `expander_no_llm()`, `len()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestDecompose.test_decompose_preserves_question_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 83–92 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_decompose_preserves_question_pattern(self):
```

decompose: soru kalibini korur (? ile biter).

**Calls:** `expander_no_llm()`, `endswith()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestDecompose.test_decompose_single_query_no_false_positive()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 94–103 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_single_query_no_false_positive(self):
```

decompose: tek kelimeli 've' iceren sorgulari ayirmaz.

**Calls:** `expander_no_llm()`, `isinstance()`, `len()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestDecompose.test_decompose_returns_original()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 105–113 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_returns_original(self):
```

decompose: sonucta orijinal sorgu mevcut.

**Calls:** `expander_no_llm()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


## Class: `TestExpandDecomposeIntegration`

expand() + decompose() birlikte calisma.

**Methods:** 4

### `TestExpandDecomposeIntegration.test_expand_returns_all_keys()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 286–296 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_expand_returns_all_keys(self):
```

expand: beklenen tum key'leri dondurur.

**Calls:** `expand()`, `expander_no_llm()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestExpandDecomposeIntegration.test_expand_extracts_legal_terms()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 298–306 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_expand_extracts_legal_terms(self):
```

expand: hukuki terimleri cikarir.

**Calls:** `expand()`, `expander_no_llm()`, `len()`, `any()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestExpandDecomposeIntegration.test_expand_generates_variations_without_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 308–316 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_expand_generates_variations_without_llm(self):
```

expand: LLM'siz basit varyasyon uretir.

**Calls:** `expand()`, `expander_no_llm()`, `len()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestExpandDecomposeIntegration.test_decompose_called_on_complex_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 318–328 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_decompose_called_on_complex_query(self):
```

decompose: karmaşik sorguda complex=True.

**Calls:** `expander_no_llm()`, `isinstance()`, `decompose()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


## Class: `TestExtractQuestionPattern`

QueryExpansion._extract_question_pattern() testleri.

**Methods:** 3

### `TestExtractQuestionPattern.test_extract_nedir_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 208–215 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_extract_nedir_pattern(self):
```

_extract_question_pattern: 'nedir?' bulur.

**Calls:** `expander_no_llm()`, `_extract_question_pattern()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestExtractQuestionPattern.test_extract_nelerdir_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 217–224 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_extract_nelerdir_pattern(self):
```

_extract_question_pattern: 'nelerdir?' bulur.

**Calls:** `expander_no_llm()`, `_extract_question_pattern()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestExtractQuestionPattern.test_extract_default_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 226–233 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_extract_default_pattern(self):
```

_extract_question_pattern: bilinmeyen -> ' nedir?' varsayilan.

**Calls:** `expander_no_llm()`, `_extract_question_pattern()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


## Class: `TestHyDE`

QueryExpansion._hyde_document() testleri.

**Methods:** 3

### `TestHyDE.test_hyde_with_llm_returns_string()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 243–256 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_hyde_with_llm_returns_string(self):
```

_hyde_document: mock LLM ile string doner.

**Calls:** `MagicMock()`, `isinstance()`, `len()`, `_hyde_document()`, `expander()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestHyDE.test_hyde_without_llm_returns_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 258–265 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_hyde_without_llm_returns_empty(self):
```

_hyde_document: LLM yoksa bos string doner.

**Calls:** `expander_no_llm()`, `_hyde_document()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestHyDE.test_hyde_llm_error_returns_empty()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 267–276 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_hyde_llm_error_returns_empty(self):
```

_hyde_document: LLM hatasinda bos string doner.

**Calls:** `RuntimeError()`, `MagicMock()`, `_hyde_document()`, `expander()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


## Class: `TestRebuildQuestion`

QueryExpansion._rebuild_question() testleri.

**Methods:** 3

### `TestRebuildQuestion.test_rebuild_adds_question_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 173–180 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rebuild_adds_question_pattern(self):
```

_rebuild_question: soru kalibini ekler.

**Calls:** `expander_no_llm()`, `_rebuild_question()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestRebuildQuestion.test_rebuild_preserves_existing_question()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 182–189 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rebuild_preserves_existing_question(self):
```

_rebuild_question: var olan soruyu dokunmaz.

**Calls:** `expander_no_llm()`, `_rebuild_question()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestRebuildQuestion.test_rebuild_capitalizes()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 191–198 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_rebuild_capitalizes(self):
```

_rebuild_question: ilk harfi buyutur.

**Calls:** `expander_no_llm()`, `isupper()`, `_rebuild_question()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


## Class: `TestSplitQuery`

QueryExpansion._split_query() testleri.

**Methods:** 4

### `TestSplitQuery.test_split_by_ve_returns_two()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 123–131 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_split_by_ve_returns_two(self):
```

_split_query: 've' ile 2 parca.

**Calls:** `_split_query()`, `expander_no_llm()`, `len()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestSplitQuery.test_split_rebuilds_questions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 133–142 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_split_rebuilds_questions(self):
```

_split_query: parcalari tam soru haline getirir.

**Calls:** `_split_query()`, `expander_no_llm()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestSplitQuery.test_split_single_part_returns_original()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 144–152 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_split_single_part_returns_original(self):
```

_split_query: tek parca ise orijinali doner.

**Calls:** `_split_query()`, `expander_no_llm()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`


### `TestSplitQuery.test_split_empty_parts_filtered()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_query_expansion_extended.py` |
| **Line** | 154–163 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_split_empty_parts_filtered(self):
```

_split_query: bos parcalari filtreler.

**Calls:** `_split_query()`, `expander_no_llm()`, `len()`, `all()`

**Imports:** `unittest.mock.MagicMock`, `query_expansion.QueryExpansion`

