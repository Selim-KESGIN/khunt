# test_schema.py
**Path:** `/home/gm/_rag_system_pro/tests/test_schema.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 12

---

## Imports

- `unittest`

## Class: `TestSchema`

Source-level: schema.sql dogrulama.

**Methods:** 11

### `TestSchema.setUpClass()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 17–19 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUpClass(cls):
```

**Calls:** `open()`, `read()`

**Imports:** `unittest`


### `TestSchema.test_yargitay_kararlari_table()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 21–24 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_yargitay_kararlari_table(self):
```

yargitay_kararlari tablosu mevcut.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_yargitay_columns()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 26–33 |
| **Type** | method |
| **Complexity** | 2  |

**Signature:**
```python
def test_yargitay_columns(self):
```

yargitay_kararlari kritik sutunlari icerir.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_yargitay_fts_index()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 35–38 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_yargitay_fts_index(self):
```

yargitay_kararlari FTS GIN indeksi var.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_yargitay_daire_tarih_index()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 40–42 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_yargitay_daire_tarih_index(self):
```

yargitay daire+tarih bileşik indeksi var.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_yargitay_emsal_index()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 44–46 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_yargitay_emsal_index(self):
```

yargitay emsal kismi indeksi var.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_danistay_kararlari_table()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 48–51 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_danistay_kararlari_table(self):
```

danistay_kararlari tablosu mevcut.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_danistay_fts_index()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 53–55 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_danistay_fts_index(self):
```

danistay_kararlari FTS GIN indeksi var.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_danistay_daire_tarih_index()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 57–59 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_danistay_daire_tarih_index(self):
```

danistay daire+tarih bileşik indeksi var.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_dokuman_versiyonlari_table()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 61–64 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_dokuman_versiyonlari_table(self):
```

dokuman_versiyonlari tablosu mevcut.

**Calls:** `assertIn()`

**Imports:** `unittest`


### `TestSchema.test_doc_id_unique()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_schema.py` |
| **Line** | 66–68 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_doc_id_unique(self):
```

doc_id UNIQUE kisitli.

**Calls:** `assertIn()`

**Imports:** `unittest`

