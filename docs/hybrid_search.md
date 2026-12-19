# hybrid_search.py
**Path:** `/home/gm/_rag_system_pro/hybrid_search.py`
**Functions:** 3 | **Classes:** 5
**Chunks:** 52

---

## Imports

- `concurrent.futures`
- `config.get_config`
- `connectors.postgres_connector.PostgresConnector`
- `connectors.registry_bootstrap.list_active_sources`
- `constants.CROSS_ENCODER_THRESHOLD`
- `constants.TAIL_FUSION_THRESHOLD`
- `dataclasses.dataclass`
- `dataclasses.field`
- `embedder_factory.EmbedderFactory`
- `graph_manager.Neo4jManager`
- `graph_search.GraphSearchConnector`
- `interfaces.EmbedderInterface`
- `llm_service.LLMService`
- `logging`
- `math`
- `numpy`
- `observability.langfuse_tracer.langfuse_tracer`
- `opentelemetry.trace`
- `os`
- `psycopg2`
- `psycopg2.extras.RealDictCursor`
- `qdrant_manager.QdrantManager`
- `query_cache.QueryCache`
- `query_expansion.QueryExpansion`
- `re`
- `time`
- `torch`
- `transformers.AutoModelForSequenceClassification`
- `transformers.AutoTokenizer`
- `typing.Any`

## Functions

### `detect_query_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 55–99 |
| **Type** | function |
| **Complexity** | 6  |
| **Called by** | `run()`, `_search_internal()` |

**Signature:**
```python
def detect_query_type(query: str) -> str:
```

Sorgunun STRUCTURAL (yapısal) veya NARRATIVE (hikaye) olduğunu tespit et.

Session 6: Hikaye bazlı sorgularda HyDE ve AND bypass için pipeline yönlendirme.
Milisaniyeler içinde çalışır (regex tabanlı, LLM çağrısı yok).

Karar Mantığı:
    1. Yasal kısaltma varsa → STRUCTURAL
    2. Pozitif regex eşleşmesi varsa ve blacklist'e takılmamışsa → STRUCTURAL
    3. Hiçbiri yoksa veya blacklist'e takılmışsa → NARRATIVE

Args:
    query: Kullanıcı sorgusu.

Returns:
    "STRUCTURAL" veya "NARRATIVE"

Exa

**Calls:** `search()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `_generate_hyde_narrative()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 102–136 |
| **Type** | function |
| **Complexity** | 2  |
| **Called by** | `_execute_single_subquery()` |

**Signature:**
```python
def _generate_hyde_narrative(query: str) -> str:
```

Session 6: Hikaye bazli sorgular icin bagimsiz HyDE dokuman uretici.

QueryExpansion'dan bagimsiz calisir; kendi LLM baglantisini kurar.
Strict legal template ile prompt zehirlenmesini engeller.
Gemma 4 think tag'lerini temizler.

Args:
    query: Kullanici hikayesi (NARRATIVE tipi).

Returns:
    Uretilen hukuki kurgusal metin, veya hata durumunda "".

**Calls:** `generate()`, `LLMService()`, `sub()`, `strip()`, `warning()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `test_hybrid_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2377–2423 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def test_hybrid_search():
```

Hybrid search'i test et

**Calls:** `close()`, `AssertionError()`, `print()`, `enumerate()`, `HybridSearchEngine()`, `_reciprocal_rank_fusion()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


## Class: `ClarificationNeeded`

Kullanici sorgusu belirsiz oldugunda API short-circuit icin kullanilir.

**Methods:** 1

### `ClarificationNeeded.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 159–160 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, suggestions: list[str]):
```

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


## Class: `HybridSearchEngine`

Hibrit arama motoru - tum asamalari birlestirir.

Kullanim:
    # Otomatik embedder (config'e gore BGE3 veya ONNX)
    engine = HybridSearchEngine()
    results = engine.search("Egitim kanunu amac maddesi nedir?", top_k=10)

    # Ozel embedder
    from bge_embedder import BGE3Embedder
    engine = HybridSearchEngine(embedder=BGE3Embedder())

Args:
    embedder: EmbedderInterface implementasyonu; None ise
        EmbedderFactory.create() ile otomatik olusturulur.
    qdrant_manager: QdrantManage

**Methods:** 29

### `HybridSearchEngine.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 602–677 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `type()`, `hasattr()`, `QdrantManager()`, `get_config()`, `warm_up()`, `create()`, `PostgreSearch()`, `getenv()`, `lower()`, `warning()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._get_query_cache()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 679–701 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def _get_query_cache(self) -> Any:
```

Query cache instance'ini lazy olarak dondur.

Returns:
    QueryCache instance veya None (devre disi ise).

Side Effects:
    Ilk cagrida QueryCache olusturulur (lazy init).

**Calls:** `info()`, `hasattr()`, `QueryCache()`, `warning()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._normalize_scores()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 703–717 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_relative_score_fusion()` |

**Signature:**
```python
def _normalize_scores(self, results: list[dict], score_key: str) -> None:
```

Min-Max Normalizasyonu (0.0 - 1.0). In-place gunceller.

**Calls:** `max()`, `min()`, `get()`, `float()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._relative_score_fusion()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 719–767 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `_reciprocal_rank_fusion()` |

**Signature:**
```python
def _relative_score_fusion(
```

Relative Score Fusion (RSF): Min-Max norm + Weighted Sum.
BM25 ve Vector sonuclarini normalize edip agirlikli toplar.

**Calls:** `get()`, `_normalize_scores()`, `items()`, `append()`, `sort()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._safe_lower_tr()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 788–795 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_extract_query_tokens()`, `_and_filter()` |

**Signature:**
```python
def _safe_lower_tr(text: str) -> str:
```

Turkish-safe lowercase: İ → i, I → ı before standard lower().

Python's str.lower() fails for Turkish dotted İ (capital I with dot),
producing 'i̇' (combining dot) instead of plain 'i'. This causes
text matching failures in AND filter and token extraction.

**Calls:** `lower()`, `replace()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._extract_query_tokens()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 798–812 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def _extract_query_tokens(cls, query: str) -> list[str]:
```

Extract meaningful tokens from a query without using LLM.

Uses regex word extraction + Turkish stopword filtering.
Returns deduplicated, lowercased tokens in original order.

**Calls:** `append()`, `set()`, `_safe_lower_tr()`, `findall()`, `add()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._extract_law_code()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 815–830 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_search_internal()` |

**Signature:**
```python
def _extract_law_code(cls, query: str) -> tuple[str, str] | None:
```

Extract law code and article number from a structural query.

Returns (law_code, article_num) or None if not a structural query.
Examples: 'TCK 102' → ('TCK', '102'), 'TTK madde 55' → ('TTK', '55')

**Calls:** `search()`, `group()`, `upper()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._and_filter()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 849–911 |
| **Type** | method |
| **Complexity** | 12 ⚠️ |

**Signature:**
```python
def _and_filter(
```

Filter results by BM25 token intersection (AND logic).

When law_code is detected: AND filter relaxes automatically (min_overlap=1)
and domain-aware penalization (×0.3) handles false positives.

When no law_code: strict AND is applied (all tokens must overlap).
Adaptive fallback to relax_mode if strict AND yields too few results.

Args:
    fused: RRF-fused result list with 'text', 'title', 'doc_type' fields.
    query_tokens: Extracted meaningful tokens from the query.
    law_code: Extracted l

**Calls:** `any()`, `get()`, `sum()`, `append()`, `len()`, `set()`, `_safe_lower_tr()`, `max()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._apply_heuristic_boosts()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 913–1020 |
| **Type** | method |
| **Complexity** | 30 ⚠️ |

**Signature:**
```python
def _apply_heuristic_boosts(self, fused: list[dict]) -> None:
```

Otorite ve guncellik bazli heuristik skor eklemeleri (In-place).

Hiyerarsi:
İBK (+0.25) > HGK (+0.15) > Daire karari (+0.05) > Kanun (+0.10)
+ Neo4j Graph otorite skoru (+0.0–0.10)

**Calls:** `str()`, `execute_read()`, `min()`, `get()`, `max()`, `items()`, `append()`, `lower()`, `split()`, `log()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._filter_by_legal_domain()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1022–1068 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |

**Signature:**
```python
def _filter_by_legal_domain(
```

Alakasiz hukuk alanindan gelen belgeleri filtrele.

Orn: 'civil' domain'de ceza mahkemesi kararlari elenir.
'crime' domain'de aile mahkemesi kararlari elenir.

**Calls:** `append()`, `lower()`, `get()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1070–1111 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `_extract_query_references()`, `main()`, `run()`, `run_stream()`, `run_multi_turn()`, `search()`, `search_rag()`, `handle_search()` |

**Signature:**
```python
def search(
```

Hybrid search with OpenTelemetry tracing wrapper.

Args:
    score_threshold: Cosine similarity esik degeri. None ise
        top_k sabit limitle calisir (eski mod). Verilirse
        esik ustu tum sonuclar donulur, top_k goz ardi edilir.

**Calls:** `str()`, `start_as_current_span()`, `set_attribute()`, `len()`, `record_exception()`, `_search_internal()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._route_search_path()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1113–1146 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def _route_search_path(
```

Gatekeeper: classify intent and determine fast vs smart path.

Returns:
    (is_fast_path, intent, sub_queries, is_listing)

**Calls:** `get()`, `info()`, `len()`, `decompose()`, `QueryExpansion()`, `classify_intent()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._execute_single_subquery()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1148–1220 |
| **Type** | method |
| **Complexity** | 14 ⚠️ |

**Signature:**
```python
def _execute_single_subquery(
```

Execute BM25 + Vector search for a single sub-query.

Args:
    is_narrative: Session 6 — hikaye bazli sorgularda HyDE'i zorla açar.

**Calls:** `get()`, `error()`, `_generate_hyde_narrative()`, `append()`, `PostgreSearch()`, `connect()`, `expand_query_for_embedding()`, `tolist()`, `encode_single()`, `search()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._colbert_maxsim_rerank()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1222–1302 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |

**Signature:**
```python
def _colbert_maxsim_rerank(
```

Faz 6 - L4: Geliştirilmiş ve Optimize Edilmiş ColBERT MaxSim Rerank.

Batch retrieve ile Qdrant round-trip darboğazını engeller.
Min-Max normalizasyon + fusion_score harmanlama.

**Calls:** `str()`, `min()`, `hasattr()`, `get()`, `retrieve()`, `sum()`, `getattr()`, `append()`, `float()`, `len()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._reciprocal_rank_fusion()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1305–1307 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_pipeline()`, `test_hybrid_search()` |

**Signature:**
```python
def _reciprocal_rank_fusion(self, bm25_results: list[dict], vector_results: list[dict], top_k: int = 100) -> list[dict]:
```

Test kodlarının kırılmaması için alias.

**Calls:** `_relative_score_fusion()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.load_vram_matrix()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1313–1371 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |

**Signature:**
```python
def load_vram_matrix(self) -> bool:
```

Tüm dense vektörleri Qdrant'tan çekip GPU VRAM'e yükle.

**Calls:** `error()`, `norm()`, `scroll()`, `append()`, `time()`, `connect()`, `element_size()`, `numel()`, `info()`, `tensor()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._vram_gpu_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1373–1391 |
| **Type** | method |
| **Complexity** | 3  |

**Signature:**
```python
def _vram_gpu_search(self, query_vector: list[float], top_k: int = 100) -> list[dict]:
```

GPU matmul: sorgu × VRAM matrisi → cosine similarity → top-k.

**Calls:** `min()`, `unsqueeze()`, `squeeze()`, `float()`, `len()`, `matmul()`, `range()`, `item()`, `append()`, `topk()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.unload_vram()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1393–1402 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def unload_vram(self):
```

VRAM matrisini temizle.

**Calls:** `info()`, `empty_cache()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._rerank_fused_results()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1404–1453 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `_search_internal()` |

**Signature:**
```python
def _rerank_fused_results(
```

Cross-encoder rerank with score normalization. Returns elapsed time.

**Calls:** `min()`, `get()`, `error()`, `max()`, `time()`, `len()`, `range()`, `rerank()`, `enumerate()`, `info()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._structural_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1455–1664 |
| **Type** | method |
| **Complexity** | 30 ⚠️ |
| **Called by** | `_search_internal()` |

**Signature:**
```python
def _structural_search(
```

Yapısal sorguları (TCK 102, CMK 250) direkt PostgreSQL'den getir.

FTS sayıları indekslemediği için ILIKE kullanır.
Çoklu kanun sorgularında (TCK 102, CMK 250 ve TMK 166) tüm eşleşenleri bulur.
None dönerse normal pipeline'a devam edilir.

**Calls:** `group()`, `get()`, `SearchResult()`, `upper()`, `connect()`, `search()`, `append()`, `findall()`, `fetchone()`, `len()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._search_internal()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 1666–2061 |
| **Type** | method |
| **Complexity** | 66 ⚠️ |
| **Called by** | `search()` |

**Signature:**
```python
def _search_internal(
```

Tam hibrit arama: BM25 + Vector + RRF + Rerank.

Pipeline: 1. BM25 FTS → 2. Vector search → 3. RRF fusion → 4. Rerank → 5. Format

score_threshold verilirse (orn. 0.65), top_k limiti kaldirilir ve
esik uzeri tum sonuclar donulur. LLM context dolana kadar ekleme yapilir.

**Calls:** `ClarificationNeeded()`, `get()`, `hasattr()`, `_extract_law_code()`, `_format_search_results()`, `_inject_hard_constraints()`, `as_completed()`, `insert()`, `_structural_search()`, `split()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._inject_hard_constraints()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2063–2119 |
| **Type** | method |
| **Complexity** | 14 ⚠️ |
| **Called by** | `_search_internal()` |

**Signature:**
```python
def _inject_hard_constraints(
```

Kritik normlari (TMK 1023, IBK) PostgreSQL'den zorla cekip havuza ekle.

**Calls:** `execute()`, `close()`, `SearchResult()`, `fetchall()`, `cursor()`, `get_config()`, `max()`, `find()`, `connect()`, `lower()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._dedup_search_results()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2123–2140 |
| **Type** | method |
| **Complexity** | 5  |

**Signature:**
```python
def _dedup_search_results(
```

Deduplicate search results keeping highest score per doc_id.

**Calls:** `values()`, `list()`, `get()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine._format_search_results()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2143–2165 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_search_internal()` |

**Signature:**
```python
def _format_search_results(raw: list[dict]) -> list[SearchResult]:
```

Convert raw result dicts to SearchResult objects.

**Calls:** `str()`, `get()`, `SearchResult()`, `bool()`, `append()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.format_for_llm()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2167–2203 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `search()`, `handle_search()`, `test_format_for_llm()`, `search()` |

**Signature:**
```python
def format_for_llm(
```

Sonuclari LLM prompt formatina cevir.

Format:
=== KAYNAK 1 ===
[TCK Madde 102] 5237 sayili Turk Ceza Kanunu
Madde metni...

=== KAYNAK 2 ===
[Yargitay 12. CD, 2021/1234] Karar metni...

**Calls:** `enumerate()`, `append()`, `join()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2205–2216 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self) -> "HybridSearchEngine":
```

Context manager giris.

Returns:
    HybridSearchEngine: self.

Kullanim:
    with HybridSearchEngine(embedder, qm) as engine:
        results = engine.search("sorgu")
    # close() otomatik cagrilir

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2218–2229 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __exit__(self, exc_type, exc_val, exc_tb) -> None:
```

Context manager cikis; kaynaklari temizle.

Side Effects:
    close() cagrilarak alt bilesenler temizlenir.
    Exception varsa loglanir.

**Calls:** `getLogger()`, `error()`, `str()`, `close()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2231–2234 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self):
```

Kaynaklari temizle

**Calls:** `close()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `HybridSearchEngine.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 2240–2370 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

Hybrid search motoru saglik durumunu kontrol et.

PostgreSQL, embedder, qdrant ve reranker alt bilesenlerinin
durumunu raporlar.

Returns:
    Dict:
        - status: "ok" | "warning" | "critical"
        - component: "HybridSearchEngine"
        - message: Ozet aciklama
        - bm25_weight: BM25 agirlik degeri
        - vector_weight: Vektor agirlik degeri
        - use_reranker: Reranker aktif mi
        - (opsiyonel) subcomponents: Alt bilesen durumlari

Performance:
    O(1); state kontrol

**Calls:** `get_memory_stats()`, `type()`, `str()`, `get()`, `values()`, `upper()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


## Class: `PostgreSearch`

PostgreSQL pgvector FTS/BM25 arama.

DINAMIK KAYNAK DESTEGI:
Artik sadece sabit tablolar degil, search_sources'tan
okunan TUM kaynaklarda arama yapar. Yeni kaynak icin
kod degisikligi gerekmez; search_sources tablosuna
INSERT yapilir.

Gereksinimler:
- PostgreSQL 14+ with pgvector extension
- tsvector index on text columns
- search_sources tablosu (dinamik kaynaklar)

**Methods:** 9

### `PostgreSearch.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 269–273 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, dsn: str | None = None):
```

**Calls:** `get_config()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch._load_connectors()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 279–296 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `search_all_sources()` |

**Signature:**
```python
def _load_connectors(self) -> None:
```

search_sources tablosundan dinamik connector'lari yukle.

**Calls:** `get()`, `list_active_sources()`, `append()`, `len()`, `info()`, `from_db_record()`, `warning()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch.reload_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 298–302 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `test_reload_sources()`, `reload_search_sources()`, `register_search_source()` |

**Signature:**
```python
def reload_sources(self) -> None:
```

Yeni kaynak eklendiginde cache'i temizle.

**Calls:** `info()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch._ensure_connected()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 304–322 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `collection_exists()`, `create_collection()`, `finalize_bulk_ingest()`, `_create_payload_indexes()`, `delete_collection()`, `get_collection_info()`, `upsert_chunks()`, `search()` |

**Signature:**
```python
def _ensure_connected(self):
```

Lazy connection: baglanti yoksa kur.

**Calls:** `fetchone()`, `execute()`, `type()`, `cursor()`, `error()`, `connect()`, `warning()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch._search_with_connector()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 324–343 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `search_all_sources()` |

**Signature:**
```python
def _search_with_connector(
```

Tek bir PostgresConnector ile arama yap.

BM25 skoru ekleyerek HybridSearchEngine formatina donusturur.

**Calls:** `search()`, `get()`, `warning()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch.search_all_sources()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 345–411 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `search_kanunlar()`, `search_yonetmelikler()`, `_execute_single_subquery()`, `test_search_all_sources_empty()` |

**Signature:**
```python
def search_all_sources(
```

TUM dinamik kaynaklarda arama yap.

search_sources tablosundaki aktif kaynaklardan
sonuclari birlestirir. Yeni kaynak eklemek icin
kod degisikligi gerekmez.

Args:
    query: Arama sorgusu.
    top_k: Her kaynaktan max sonuc.
    doc_types: Filtrelenecek doc_type'lar (None = hepsi).
    doc_ids: Filtrelenecek doc_id'ler (None = hepsi).

Returns:
    Tüm kaynaklardan sonuclar (kaynak ismi ile birlikte).

**Calls:** `extend()`, `_load_connectors()`, `get()`, `items()`, `lower()`, `_search_with_connector()`, `max()`, `strip()`, `sort()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch.search_kanunlar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 413–424 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def search_kanunlar(
```

Kanunlar tablosunda FTS ara.

NOT: Bu metod backward compatibility icin korunmustur.
Yeni kod search_all_sources() kullanmalidir.

**Calls:** `search_all_sources()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch.search_yonetmelikler()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 426–435 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def search_yonetmelikler(
```

Yonetmelikler tablosunda FTS ara.

NOT: Backward compatibility; yeni kod search_all_sources() kullanir.

**Calls:** `search_all_sources()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `PostgreSearch.close()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 439–453 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `_check_postgresql()`, `_check_qdrant()`, `_check_neo4j()`, `get_queue_status()`, `consume_tokens()`, `_get_tokens()`, `_init_bucket()`, `record_search()` |

**Signature:**
```python
def close(self) -> None:
```

PostgreSQL baglantisini kapat.

Lazy connection yonetimi: baglanti acilmissa kapatir,
acilmissa hicbir sey yapmaz (idempotent).

Side Effects:
    self.conn kapatilir ve None yapilir.

Raises:
    None; baglanti hatasi durumunda sessizce gecilir.

**Calls:** `close()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


## Class: `Reranker`

Cross-Encoder Reranker.

Model: BAAI/bge-reranker-m3 veya benzeri
Her (query, document) cifti icin relevance skoru uretir.

**Methods:** 3

### `Reranker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 464–482 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `info()`, `lower()`, `get_config()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `Reranker._load()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 484–522 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get()`, `__init__()`, `generate()`, `generate_stream()`, `rerank()` |

**Signature:**
```python
def _load(self):
```

Lazy load: Reranker modelini ilk kullanimda yukler.

transformers ve torch modulleri method icerisinde import edilir;
bu sayede Reranker olusturulurken (__init__) bu agir bagimli-
liliklar yuklenmez. Kullanici sadece BM25+Vector arama yapacaksa
reranker hic yuklenmez, bellek ve baslangic suresi kazanilir.

Lazy Import Nedeni:
    transformers (~500MB) + torch (~1GB) toplam ~1.5GB bellek
    kullanir. Reranker kullanilmayacaksa bu maliyet gereksizdir.

**Calls:** `to()`, `is_available()`, `from_pretrained()`, `eval()`, `info()`, `device()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `Reranker.rerank()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 524–573 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_rerank_fused_results()`, `test_all_fused_elements_have_final_score()`, `test_doc_ids_preserved_after_rerank_sort()` |

**Signature:**
```python
def rerank(
```

Dokumanlari sorguya gore rerank et.

Args:
    query: Kullanici sorgusu
    documents: Dokuman metinleri
    
Returns:
    Her dokuman icin relevance skoru (0-1 arasi)

**Calls:** `extend()`, `to()`, `softmax()`, `squeeze()`, `_load()`, `tokenizer()`, `len()`, `no_grad()`, `model()`, `tolist()`

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


## Class: `SearchResult`

Hibrit arama sonucunu temsil eden immutable veri yapisi.

Multi-stage retrieval pipeline (BM25 -> Vector -> RRF -> Rerank)
sonucunda uretilen zenginlestirilmis arama sonucu.

Args:
    chunk_id: Qdrant'taki benzersiz nokta ID'si
    doc_id: Dokuman ID (ornegin "kanun_1739")
    doc_type: Dokuman tipi ("kanun" | "yonetmelik" | "yargitay" | "danistay")
    title: Dokuman basligi
    section_path: Hiyerarsik yol (ornegin "KISIM I > Madde 5 > f.2")
    text: Chunk metni
    bm25_score: PostgreSQL FT

**Methods:** 2

### `SearchResult.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 219–229 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def __post_init__(self):
```

Dataclass olusturulduktan sonra calisir.

legal_refs'in None olmasini engeller (defensive programming).
Gelecekte ek validasyonlar buraya eklenebilir.

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`


### `SearchResult.to_context()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/hybrid_search.py` |
| **Line** | 231–250 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def to_context(self) -> dict[str, str]:
```

LLM context formatina cevirir.

Returns:
    Dict[str, str]: LLM prompt'una entegre edilecek context sozlugu:
        - text: Chunk metni (PII icerebilir, kullanici girdisi)
        - source: "{title} | {section_path}" formatinda kaynak bilgisi
        - type: Dokuman tipi
        - score: Nihai skor (4 ondalik)

Performance:
    O(1) - sabit zamanli string birlestirme.

**Imports:** `concurrent.futures`, `logging`, `os`, `time`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `psycopg2`

