# semantic_chunker.py
**Path:** `/home/gm/_rag_system_pro/semantic_chunker.py`
**Functions:** 1 | **Classes:** 4
**Chunks:** 27

---

## Imports

- `config.ChunkingConfig`
- `config.get_config`
- `dataclasses.dataclass`
- `dataclasses.field`
- `interfaces.ChunkerInterface`
- `logging`
- `numpy`
- `re`
- `sklearn.feature_extraction.text.TfidfVectorizer`
- `sklearn.preprocessing.normalize`
- `typing.Any`

## Functions

### `test_chunker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 1136–1211 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def test_chunker():
```

Semantic chunker'i ornek metinlerle test et

**Calls:** `SemanticChunker()`, `min()`, `sum()`, `max()`, `len()`, `sorted()`, `print()`, `enumerate()`, `chunk_document()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


## Class: `Chunk`

Bir chunk'u temsil eden veri yapisi

**Methods:** 2

### `Chunk.__post_init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 62–68 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __post_init__(self):
```

**Calls:** `int()`, `len()`, `split()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `Chunk.to_dict()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 70–103 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `search_advanced()`, `_send_progress()`, `get_history()`, `health()`, `_chunk_to_payload()`, `get_cache_performance()`, `test_document_to_dict()`, `search()` |

**Signature:**
```python
def to_dict(self) -> dict[str, Any]:
```

Chunk'u Qdrant payload formatina cevir.

QdrantManager.upsert_chunks() tarafindan cagrilarak
Chunk objesinin tamamini payload sozlugune donusturur.

Returns:
    Dict:
        - text: Chunk metni
        - metadata: doc_id, doc_type, title, section_path,
          legal_refs, char_count, token_estimate,
          hierarchy_level, position, prev/next summary

Side Effects:
    Yok; saf (pure) donusturme fonksiyonudur.

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


## Class: `LegalStructureParser`

Hukuki metnin yapisal ogelerini parse eder.
Kanunlar: KISIM > BOLUM > AYRI BOLUM > Madde > Fikra > Bent
Yonetmelikler: BOLUM > Madde > Fikra > Bent  
Kararlar: Konu > Hukum > Gerekce

**Methods:** 4

### `LegalStructureParser.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 213–215 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self):
```

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `LegalStructureParser.detect_structure_level()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 217–271 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `_split_into_units()` |

**Signature:**
```python
def detect_structure_level(self, line: str) -> tuple[int, str | None]:
```

Bir satirin yapisal seviyesini tespit eder.

Returns:
    (seviye, etiket) - seviye 0 ise yapisal kirilma degil

Kanun:     KISIM(1) > BOLUM(2) > Madde(3) > Fikra(4) > Bent(5)
Yonetmelik: BOLUM(2) > Madde(3) > Fikra(4) > Bent(5)
Karar:     Konu(1) > Hukum(2) > Gerekce(3)

**Calls:** `search()`, `match()`, `strip()`, `group()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `LegalStructureParser.extract_legal_references()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 273–292 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_extract_query_references()`, `_calculate_composite_scores()`, `_split_large_chunks()`, `chunk_document()` |

**Signature:**
```python
def extract_legal_references(self, text: str) -> list[str]:
```

Metindeki hukuki atiflari cikarir (cache'li)

**Calls:** `extend()`, `str()`, `fromkeys()`, `clear()`, `list()`, `len()`, `isinstance()`, `findall()`, `strip()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `LegalStructureParser.has_topic_shift()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 294–297 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `_calculate_composite_scores()` |

**Signature:**
```python
def has_topic_shift(self, text: str) -> bool:
```

Metinde ani konu degisimi var mi?

**Calls:** `any()`, `lower()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


## Class: `ParentChildChunker`

İki seviyeli chunking — yapısal sınır (section_path) tabanlı.

Parent: Aynı bölüm/madde altındaki child'ların birleşimi.
        LLM'e bağlam olarak beslenir.
Child:  SemanticChunker'ın normal çıktısı.
        Vektör araması bunun üzerinde yapılır.

Kullanım:
    base = SemanticChunker()
    chunker = ParentChildChunker(base)
    result = chunker.chunk_document(text, doc_id, doc_type)
    # result["parent_chunks"] → LLM context
    # result["child_chunks"]  → Embedding + Qdrant

**Methods:** 3

### `ParentChildChunker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 1011–1013 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, base_chunker: SemanticChunker) -> None:
```

**Calls:** `info()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `ParentChildChunker.chunk_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 1015–1074 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `main()`, `chunk_batch()`, `chunk_document()`, `test_chunker()`, `_process_document()`, `_chunk_single_doc()`, `test_step1_chunking()`, `main()` |

**Signature:**
```python
def chunk_document(
```

Returns:
    {
        "parent_chunks": [{"id": str, "text": str, "path": str}, ...],
        "child_chunks": [Chunk, ...],  # parent_text doldurulmuş
    }

**Calls:** `join()`, `append()`, `len()`, `debug()`, `chunk_document()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `ParentChildChunker.detect_section_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 1080–1132 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |

**Signature:**
```python
def detect_section_type(self, line: str) -> str:
```

FAZ 2.3: Bir satirin section_type'ini tespit et (Faz 1.5 entegrasyonu).

Bu metod Faz 1.5 preprocessing'den gelen yapilandirilmis
metinlerdeki section anchor'larini tespit eder.
detect_structure_level ile birlikte kullanilir.

Args:
    line: Parse edilecek satir.

Returns:
    str: Section type ("hüküm", "gerekçe", "karşı_oy", "içtihat",
         "oyçokluğu", "amaç", "kapsam", "dayanak", "genel", "özel")
         veya bos string.

**Calls:** `search()`, `lower()`, `any()`, `strip()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


## Class: `SemanticChunker`

Hukuki metinler icin semantic chunking motoru.

Algoritma:
1. Metni yapisal birimlere ayir (cumleler/fikralar)
2. Her birim icin TF-IDF vektoru olustur
3. Ardışık birimler arasi cosine similarity hesapla
4. Composite Score = similarity + structural_bonus + legal_ref_bonus - topic_shift_penalty
5. Adaptive threshold ile split karari ver
6. Kucuk chunk'lari birlestir, buyukleri bol
7. Her chunk'a metadata zenginlestirme uygula

**Methods:** 13

### `SemanticChunker.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 314–339 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, config: ChunkingConfig | None = None) -> None:
```

**Calls:** `get_config()`, `LegalStructureParser()`, `TfidfVectorizer()`, `set()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._split_into_units()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 341–396 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _split_into_units(self, text: str) -> list[dict[str, Any]]:
```

Metni islem birimlerine ayirir.
Oncelik: Fikralar > Cumleler > Satirlar

**Calls:** `detect_structure_level()`, `join()`, `len()`, `split()`, `append()`, `strip()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._calculate_similarity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 398–421 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _calculate_similarity(self, texts: list[str]) -> np.ndarray:
```

Ardisik metin birimleri arasi cosine similarity.
Ilk cagrida fit, sonra transform + tek BLAS cagrisi.
Returns: (n-1,) boyutlu similarity vektoru

**Calls:** `flatten()`, `_fallback_similarity()`, `fit()`, `sum()`, `normalize()`, `multiply()`, `len()`, `transform()`, `array()`, `warning()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._fallback_similarity()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 423–436 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_calculate_similarity()` |

**Signature:**
```python
def _fallback_similarity(self, texts: list[str]) -> np.ndarray:
```

TF-IDF basarisiz olursa basit kelime overlap kullan

**Calls:** `len()`, `lower()`, `range()`, `set()`, `split()`, `append()`, `array()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._calculate_composite_scores()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 438–475 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _calculate_composite_scores(
```

Composite score hesaplama:
score = similarity + structural_bonus + legal_ref_bonus - topic_shift_penalty

**Calls:** `min()`, `get()`, `zeros()`, `extract_legal_references()`, `len()`, `has_topic_shift()`, `range()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._adaptive_threshold()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 477–499 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _adaptive_threshold(self, scores: np.ndarray) -> float:
```

Adaptive threshold: Skorlarin istatistiksel dagilimina gore belirle.

Strateji: 
- scores < mean - 0.5*std -> dusuk (birlestir)
- scores > mean + 0.5*std -> yuksek (split)
- threshold = mean

**Calls:** `min()`, `std()`, `mean()`, `len()`, `debug()`, `max()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._merge_small_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 501–542 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _merge_small_chunks(self, chunks: list[Chunk]) -> list[Chunk]:
```

Cok kucuk chunk'lari onceki veya sonraki ile birlestir.
Hedef: Her chunk min_chunk_size ile max_chunk_size arasinda.

**Calls:** `int()`, `max()`, `len()`, `list()`, `split()`, `set()`, `append()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._split_large_chunks()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 544–593 |
| **Type** | method |
| **Complexity** | 7  |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _split_large_chunks(self, chunks: list[Chunk]) -> list[Chunk]:
```

Cok buyuk chunk'lari cumlelere gore bol.
Hedef: hard_max_chunk_size altinda.

**Calls:** `extend()`, `extract_legal_references()`, `list()`, `len()`, `split()`, `set()`, `Chunk()`, `append()`, `strip()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._apply_token_overlap()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 595–681 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _apply_token_overlap(self, chunks: list[Chunk]) -> list[Chunk]:
```

Ardışık chunk'lar arasinda token-bazli overlap uygular.

Overlap, RAG sistemlerinde kritik bir tekniktir: chunk sinirlarinda
baglam kopuklugu olusmasini engellemek icin her chunk'in sonuna
sonraki chunk'tan bir miktar metin eklenir. Bu sayede:
- Embedding vektoru daha zengin baglam icerir
- Arama sonuclarinda chunk siniri kayip yasanmaz
- LLM'e aktarilan metin daha butuncul olur

Overlap miktari config.overlap_tokens ile kontrol edilir.
Turkce icin ~3 karakter/token varsayimi kullanilir.

Args:

**Calls:** `int()`, `max()`, `find()`, `len()`, `list()`, `range()`, `split()`, `Chunk()`, `append()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker._add_context_enrichment()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 683–717 |
| **Type** | method |
| **Complexity** | 10 ⚠️ |
| **Called by** | `chunk_document()` |

**Signature:**
```python
def _add_context_enrichment(self, chunks: list[Chunk]) -> list[Chunk]:
```

Her chunk'a baglam zenginlestirmesi ekle:
- prev_chunk_summary: Onceki chunk'in ozeti
- position: first/middle/last
- section_path: Hiyerarsik yol

**Calls:** `enumerate()`, `len()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker.chunk_document()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 719–895 |
| **Type** | method |
| **Complexity** | 19 ⚠️ |
| **Called by** | `main()`, `chunk_batch()`, `chunk_document()`, `test_chunker()`, `_process_document()`, `_chunk_single_doc()`, `test_step1_chunking()`, `main()` |

**Signature:**
```python
def chunk_document(
```

Hukuki metni semantic chunk'lara ayiran ana fonksiyon.

Pipeline (8 asamali):
1. Metni yapisal birimlere ayir (KISIM/BOLUM/Madde/Fikra/Bent)
2. Birimler arasi TF-IDF cosine similarity hesapla
3. Composite score (similarity + structural + legal - topic shift)
4. Adaptive threshold belirle (istatistiksel dagilima gore)
5. Split kararlari ver ve chunk olustur
6. Post-processing: kucuk birlestir, buyuk bol
7. Token-bazli overlap uygula (config.overlap_tokens; RAG baglam kopuklugunu onler)
8. Context

**Calls:** `_calculate_similarity()`, `join()`, `get()`, `list()`, `_add_context_enrichment()`, `append()`, `_split_into_units()`, `_adaptive_threshold()`, `len()`, `flush_chunk()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker.chunk_batch()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 897–919 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def chunk_batch(
```

Batch chunking - birden cok dokuman icin.

Args:
    documents: [{'text': ..., 'doc_id': ..., 'doc_type': ..., 'title': ...}, ...]

Returns:
    Her dokuman icin Chunk listesi

**Calls:** `chunk_document()`, `get()`, `append()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`


### `SemanticChunker.health()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/semantic_chunker.py` |
| **Line** | 925–987 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `_check_onnx()`, `health()`, `health()`, `health()`, `test_health_ok()`, `test_health_failure()`, `test_health()`, `test_health_returns_ok()` |

**Signature:**
```python
def health(self) -> dict[str, Any]:
```

SemanticChunker saglik durumunu kontrol et.

Vectorizer ve config parametrelerinin gecerliligini dogrular.

Returns:
    Dict:
        - status: "ok" | "warning" | "critical"
        - component: "SemanticChunker"
        - message: Aciklama
        - (opsiyonel) min_chunk_size, max_chunk_size, threshold

Performance:
    O(1); state kontrolu, API cagrisi yok.

Security:
    Hicbir dis baglanti yapmaz; tamamen local state kontrolu.

**Calls:** `str()`, `type()`

**Imports:** `logging`, `re`, `dataclasses.dataclass`, `dataclasses.field`, `typing.Any`, `numpy`, `config.ChunkingConfig`, `config.get_config`

