# test_tek_kanun.py
**Path:** `/home/gm/_rag_system_pro/test_tek_kanun.py`
**Functions:** 7 | **Classes:** 1
**Chunks:** 13

---

## Imports

- `bge_embedder.BGE3Embedder`
- `config.get_config`
- `logging`
- `os`
- `psycopg2`
- `pytest`
- `qdrant_manager.QdrantManager`
- `semantic_chunker.SemanticChunker`
- `sys`

## Functions

### `has_postgresql()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 38–46 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def has_postgresql() -> bool:
```

PostgreSQL erisilebilirligini kontrol et.

**Calls:** `close()`, `fixture()`, `get_config()`, `connect()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `has_qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 50–59 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def has_qdrant() -> bool:
```

Qdrant erisilebilirligini kontrol et.

**Calls:** `QdrantManager()`, `fixture()`, `connect()`, `disconnect()`, `warning()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `sample_kanun()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 63–82 |
| **Type** | function |
| **Complexity** | 3  |

**Signature:**
```python
def sample_kanun(has_postgresql: bool) -> dict:
```

PostgreSQL'den ornek kanun getir.

**Calls:** `execute()`, `fetchone()`, `close()`, `cursor()`, `fixture()`, `get_config()`, `connect()`, `skip()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `chunker()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 86–88 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def chunker() -> SemanticChunker:
```

SemanticChunker instance'u.

**Calls:** `fixture()`, `SemanticChunker()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `embedder()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 92–94 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def embedder() -> BGE3Embedder:
```

BGE3Embedder instance'u.

**Calls:** `fixture()`, `BGE3Embedder()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `qdrant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 98–103 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def qdrant() -> QdrantManager:
```

QdrantManager instance'u (baglanti acik).

**Calls:** `fixture()`, `connect()`, `disconnect()`, `QdrantManager()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `main()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 252–366 |
| **Type** | function |
| **Complexity** | 10 ⚠️ |

**Signature:**
```python
def main() -> None:
```

Testi pytest olmadan dogrudan calistir.

Bu fonksiyon backward compatibility saglar; mevcut kullanim:
    python test_tek_kanun.py
hala calisir.

Her adimi sirasiyla calistirir; bir adim basarisiz olursa
sonraki adimlar atlanir.

**Calls:** `close()`, `get()`, `encode_documents()`, `connect()`, `ConnectionError()`, `search()`, `fetchone()`, `error()`, `len()`, `chunk_document()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


## Class: `TestUctanUcaPipeline`

Uctan uca pipeline testleri: chunk -> embed -> qdrant -> search.

Bu testler integration test'tir; PostgreSQL ve Qdrant calisiyor
olmalidir. Her test bir oncekinin ciktisini girdi olarak kullanir,
bu sayede gercek bir pipeline akisi simule edilir.

**Methods:** 5

### `TestUctanUcaPipeline.test_step1_chunking()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 119–145 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_step1_chunking(
```

Adim 1: Semantic chunking uygula.

**Calls:** `chunk_document()`, `enumerate()`, `info()`, `len()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `TestUctanUcaPipeline.test_step2_embedding()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 147–171 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_step2_embedding(
```

Adim 2: BGE-M3 embedding uret.

**Calls:** `get()`, `encode_documents()`, `len()`, `skip()`, `info()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `TestUctanUcaPipeline.test_step3_qdrant_upsert()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 173–201 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_step3_qdrant_upsert(
```

Adim 3: Chunk'lari ve vektorleri Qdrant'a yaz.

**Calls:** `get()`, `info()`, `create_collection()`, `collection_exists()`, `len()`, `skip()`, `upsert_chunks()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `TestUctanUcaPipeline.test_step4_search()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 203–235 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_step4_search(
```

Adim 4: Arama testi.

**Calls:** `get()`, `len()`, `tolist()`, `encode_single()`, `skip()`, `search()`, `info()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`


### `TestUctanUcaPipeline.test_step5_cleanup()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/test_tek_kanun.py` |
| **Line** | 237–245 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_step5_cleanup(
```

Adim 5: Kaynaklari temizle.

**Calls:** `unload()`, `info()`

**Imports:** `logging`, `os`, `sys`, `psycopg2`, `pytest`, `bge_embedder.BGE3Embedder`, `config.get_config`, `qdrant_manager.QdrantManager`

