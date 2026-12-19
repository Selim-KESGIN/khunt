# test_semantic_chunker_karar.py
**Path:** `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `ast`
- `unittest`

## Class: `TestSemanticChunkerKarar`

AST-level: karar chunking destegi.

**Methods:** 7

### `TestSemanticChunkerKarar.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 17–20 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestSemanticChunkerKarar.test_karar_konu_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 22–24 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_konu_pattern(self):
```

KARAR_KONU_PATTERN tanimli.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestSemanticChunkerKarar.test_karar_hukum_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 26–28 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_hukum_pattern(self):
```

KARAR_HUKUM_PATTERN tanimli.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestSemanticChunkerKarar.test_karar_gerekce_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 30–32 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_gerekce_pattern(self):
```

KARAR_GERAKCE_PATTERN tanimli.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestSemanticChunkerKarar.test_karar_daire_pattern()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 34–36 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_daire_pattern(self):
```

KARAR_DAIRE_PATTERN tanimli.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestSemanticChunkerKarar.test_detect_structure_konu()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 38–43 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_detect_structure_konu(self):
```

detect_structure_level KONU seviyesi dondurur.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestSemanticChunkerKarar.test_detect_structure_hukum()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_semantic_chunker_karar.py` |
| **Line** | 45–50 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_detect_structure_hukum(self):
```

detect_structure_level HUKUM seviyesi dondurur.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`

