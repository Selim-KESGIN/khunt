# query_expansion.py
**Path:** `/home/gm/_rag_system_pro/query_expansion.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 17

---

## Imports

- `httpx`
- `legal_term_expansion.LEGAL_TERMS`
- `llm_service.LLMService`
- `logging`
- `os`
- `re`
- `typing.Any`

## Class: `QueryExpansion`

Sorgu genişletme servisi.

LLM tabanli genişletme ve statik terim eşleme birleşimi.

Kullanim:
    expander = QueryExpansion()
    result = expander.expand("Egitim hakki nedir?")
    for v in result["variations"]:
        # Her varyasyonu ayrı arat
        search(v)

**Methods:** 16

### `QueryExpansion.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 271–273 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, llm_service: Any = None, use_llm_decompose: bool = False) -> None:
```

**Calls:** `lower()`, `get()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.expand()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 275–310 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `test_expand_returns_all_keys()`, `test_expand_extracts_legal_terms()`, `test_expand_generates_variations_without_llm()` |

**Signature:**
```python
def expand(self, query: str) -> dict[str, Any]:
```

Sorguyu genişlet.

Args:
    query: Orijinal kullanıcı sorgusu.

Returns:
    {"original", "variations", "hyde_doc", "legal_terms"}

**Calls:** `_simple_variations()`, `_extract_legal_terms()`, `_llm_variations()`, `_hyde_document()`, `warning()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._extract_legal_terms()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 312–337 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `expand()`, `expand_query_for_embedding()`, `get_suggestions()` |

**Signature:**
```python
def _extract_legal_terms(self, query: str) -> list[str]:
```

Sorgudaki hukuki terimleri LEGAL_TERMS ve LEGAL_SYNONYMS'ten bul.

**Calls:** `extend()`, `fromkeys()`, `items()`, `rstrip()`, `list()`, `len()`, `lower()`, `split()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.expand_query_for_embedding()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 339–353 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_execute_single_subquery()` |

**Signature:**
```python
def expand_query_for_embedding(self, query: str) -> str:
```

Pre-embedding semantic bridge: modern sorguyu arsiv terimleriyle zenginlestir.

Orn: 'soybaginin reddi' → 'soybaginin reddi nesep soybagi kan bagi'
Bu sayede 1923 metnindeki 'nesep' ile 2026 sorgusundaki 'soybagi'
ayni vektor uzayinda yakinlasir.

**Calls:** `lower()`, `join()`, `_extract_legal_terms()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.build_lexical_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 355–375 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_execute_single_subquery()` |

**Signature:**
```python
def build_lexical_query(self, query: str) -> str:
```

PostgreSQL FTS (BM25) icin Lexical Query uretir.

Kullanici "egitim hakki" arattiginda, eger 'egitim' ile eslesen
hukuki esanlamlilar varsa bunu '(egitim OR ogretim OR tahsil) hakki'
sekline donusturur. `websearch_to_tsquery` ile uyumludur.

**Calls:** `join()`, `items()`, `escape()`, `lower()`, `search()`, `sub()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.classify_intent()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 377–394 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_route_search_path()` |

**Signature:**
```python
def classify_intent(self, query: str) -> str:
```

Kural tabanli Intent Classification (Niyet Siniflandirmasi).

Returns:
    str: "factual", "procedural", veya "comparative"

**Calls:** `any()`, `lower()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.detect_legal_domain()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 397–440 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |

**Signature:**
```python
def detect_legal_domain(query: str) -> str:
```

Sorgunun hukuk alanini tespit et: medeni, ceza, idare, ticaret, genel.

BM25/Qdrant'ta alakasiz mahkeme turlerinden gelen sayisal token 
cakismalarini (orn: TMK 1023 → ceza karari 2016/1023 E.) engellemek 
icin kullanilir.

**Calls:** `lower()`, `split()`, `search()`, `max()`, `strip()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._simple_variations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 442–449 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `expand()`, `get_suggestions()` |

**Signature:**
```python
def _simple_variations(self, query: str, terms: list[str]) -> list[str]:
```

Basit varyasyonlar (LLM olmadan).

**Calls:** `append()`, `lower()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.get_suggestions()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 451–457 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_suggestions_with_meta()`, `_search_internal()`, `test_get_suggestions_short_query()`, `test_get_suggestions_empty()`, `document_suggestions()`, `search_suggestions_endpoint()`, `search_suggestions()` |

**Signature:**
```python
def get_suggestions(self, query: str, context: str = "") -> list[str]:
```

Eksik veya hatali sorgular icin oneriler dondurur.

**Calls:** `_simple_variations()`, `_extract_legal_terms()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._llm_variations()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 459–483 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `expand()` |

**Signature:**
```python
def _llm_variations(self, query: str) -> list[str]:
```

LLM ile varyasyon uret.

**Calls:** `isinstance()`, `generate()`, `strip()`, `split()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion.decompose()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 507–580 |
| **Type** | method |
| **Complexity** | 15 ⚠️ |
| **Called by** | `_route_search_path()`, `test_decompose_simple_query_not_complex()`, `test_decompose_with_ve_separator()`, `test_decompose_with_ayrica_separator()`, `test_decompose_with_semicolon_separator()`, `test_decompose_preserves_question_pattern()`, `test_decompose_single_query_no_false_positive()`, `test_decompose_returns_original()` |

**Signature:**
```python
def decompose(self, query: str) -> dict[str, Any]:
```

Karmasik sorguyu alt-sorgulara ayir.

Cok parcali sorulari ("ve", "ayrica", "buna gore" iceren)
tespit edip her biri icin ayri alt-sorgu uretir.
Her alt-sorgu ayri retrieval yapilir; sonuclar birlestirilir.

Args:
    query: Kullanici sorgusu.

Returns:
    {"is_complex": bool, "sub_queries": [str], "original": str,
     "is_listing": bool}

Example:
    >>> decompose("Egitim hakki ve saglik hakki nelerdir?")
    {"is_complex": True, "sub_queries": [
        "Egitim hakki nelerdir?",
        "Sa

**Calls:** `_split_query()`, `len()`, `escape()`, `_llm_decompose()`, `lower()`, `debug()`, `search()`, `strip()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._split_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 582–600 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `decompose()`, `test_split_by_ve_returns_two()`, `test_split_rebuilds_questions()`, `test_split_single_part_returns_original()`, `test_split_empty_parts_filtered()` |

**Signature:**
```python
def _split_query(self, query: str, separator: str) -> list[str]:
```

Baglacla sorguyu bol; her parcayi tam soru haline getir.

**Calls:** `_rebuild_question()`, `len()`, `lower()`, `split()`, `append()`, `_extract_question_pattern()`, `strip()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._extract_question_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 603–611 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_split_query()`, `test_extract_nedir_pattern()`, `test_extract_nelerdir_pattern()`, `test_extract_default_pattern()` |

**Signature:**
```python
def _extract_question_pattern(query: str) -> str:
```

Soru kalibini cikar ('... nedir?' -> '... nedir?').

**Calls:** `endswith()`, `lower()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._rebuild_question()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 614–625 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_split_query()`, `test_rebuild_adds_question_pattern()`, `test_rebuild_preserves_existing_question()`, `test_rebuild_capitalizes()` |

**Signature:**
```python
def _rebuild_question(part: str, pattern: str) -> str:
```

Parcayi tam soru haline getir.

**Calls:** `capitalize()`, `strip()`, `upper()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._llm_decompose()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 627–656 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `decompose()` |

**Signature:**
```python
def _llm_decompose(self, query: str) -> list[str]:
```

LLM ile sorgu ayrimi.

**Calls:** `generate()`, `isinstance()`, `len()`, `split()`, `strip()`, `warning()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`


### `QueryExpansion._hyde_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/query_expansion.py` |
| **Line** | 662–707 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `expand()`, `_execute_single_subquery()`, `test_hyde_with_llm_returns_string()`, `test_hyde_without_llm_returns_empty()`, `test_hyde_llm_error_returns_empty()` |

**Signature:**
```python
def _hyde_document(self, query: str, is_narrative: bool = False) -> str:
```

Hypothetical Document Embedding (HyDE).

LLM'e soru sorarak ideal dokuman parcasini uretir;
bu dokumanin embedding'i ile arama yapilir.

Session 6: is_narrative=True ise strict legal template kullanilir
(hikaye → hukuk dili koprusu, prompt zehirlenmesi engellenir).

**Calls:** `generate()`, `isinstance()`, `sub()`, `strip()`, `warning()`

**Imports:** `logging`, `os`, `typing.Any`, `legal_term_expansion.LEGAL_TERMS`, `httpx`, `re`, `re`, `llm_service.LLMService`

