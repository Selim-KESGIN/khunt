# test_multi_model.py
**Path:** `/home/gm/_rag_system_pro/tests/test_multi_model.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 8

---

## Imports

- `ast`
- `unittest`

## Class: `TestMultiModelSupport`

AST-level: coklu model destegi.

**Methods:** 7

### `TestMultiModelSupport.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 18–21 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestMultiModelSupport.test_model_registry_exists()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 23–25 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_model_registry_exists(self):
```

MODEL_REGISTRY sozlugu tanimli.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestMultiModelSupport.test_create_accepts_model_name()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 27–31 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_create_accepts_model_name(self):
```

create() model_name parametresi alir.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`


### `TestMultiModelSupport.test_embedder_model_env()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 33–35 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_embedder_model_env(self):
```

EMBEDDER_MODEL cevre degiskeni okunur.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestMultiModelSupport.test_e5_model_path()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 37–39 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_e5_model_path(self):
```

E5-multilingual model yolu belirtilmis.

**Calls:** `assertIn()`

**Imports:** `ast`, `unittest`


### `TestMultiModelSupport.test_sentence_transformer_class()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 41–48 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_sentence_transformer_class(self):
```

SentenceTransformerEmbedder sinifi tanimli.

**Calls:** `isinstance()`, `walk()`, `assertTrue()`

**Imports:** `ast`, `unittest`


### `TestMultiModelSupport.test_e5_branch_in_create()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_multi_model.py` |
| **Line** | 50–54 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_e5_branch_in_create(self):
```

create() e5-multilingual dallanmasi var.

**Calls:** `isinstance()`, `assertIn()`, `walk()`, `dump()`

**Imports:** `ast`, `unittest`

