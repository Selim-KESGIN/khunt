# test_chunker.py
**Path:** `/home/gm/_rag_system_pro/tests/test_chunker.py`
**Functions:** 7 | **Classes:** 0
**Chunks:** 7

---

## Imports

- `re`

## Functions

### `test_kanun_madde_pattern_matches()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 9–15 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_kanun_madde_pattern_matches():
```

MADDE pattern'i gercek kanun metnini bulur.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`


### `test_kisum_pattern_matches()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 18–23 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_kisum_pattern_matches():
```

KISIM pattern'i buyuk harfli kisum basligini bulur.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`


### `test_karar_konu_pattern_matches()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 26–31 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_konu_pattern_matches():
```

Karar KONU pattern'i mahkeme kararinda bulunur.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`


### `test_karar_hukum_pattern_matches()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 34–39 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_hukum_pattern_matches():
```

Karar HUKUM pattern'i bulunur.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`


### `test_karar_gerekce_pattern_matches()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 42–47 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_karar_gerekce_pattern_matches():
```

Karar GEREKCE pattern'i bulunur.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`


### `test_fikra_pattern_matches()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 50–57 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_fikra_pattern_matches():
```

Fikra pattern'i '(1)' formatini bulur.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`


### `test_no_false_positives_in_normal_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_chunker.py` |
| **Line** | 60–65 |
| **Type** | function |
| **Complexity** | 1  |

**Signature:**
```python
def test_no_false_positives_in_normal_text():
```

Normal metinlerde pattern match olmamali.

**Calls:** `findall()`, `compile()`, `len()`

**Imports:** `re`

