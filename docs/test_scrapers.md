# test_scrapers.py
**Path:** `/home/gm/_rag_system_pro/tests/test_scrapers.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 7

---

## Imports

- `ast`
- `unittest`

## Class: `TestScrapers`

AST-level: scraper modulleri.

**Methods:** 6

### `TestScrapers.test_resmi_gazete_scraper_syntax()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scrapers.py` |
| **Line** | 17–26 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_resmi_gazete_scraper_syntax(self):
```

resmi_gazete_scraper.py syntax hatasi yok.

**Calls:** `read()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestScrapers.test_mevzuat_scraper_syntax()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scrapers.py` |
| **Line** | 28–37 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_mevzuat_scraper_syntax(self):
```

mevzuat_scraper.py syntax hatasi yok.

**Calls:** `read()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestScrapers.test_resmi_gazete_rate_limit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scrapers.py` |
| **Line** | 39–44 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_resmi_gazete_rate_limit(self):
```

ResmiGazeteScraper delay parametresi alir.

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestScrapers.test_mevzuat_rate_limit()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scrapers.py` |
| **Line** | 46–51 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_mevzuat_rate_limit(self):
```

MevzuatScraper delay parametresi alir.

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`


### `TestScrapers.test_ingest_scraped_function()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scrapers.py` |
| **Line** | 53–62 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def test_ingest_scraped_function(self):
```

ingest_scraped_kanunlar fonksiyonu var.

**Calls:** `read()`, `assertTrue()`, `open()`, `walk()`, `isinstance()`, `parse()`

**Imports:** `ast`, `unittest`


### `TestScrapers.test_user_agent_header()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/tests/test_scrapers.py` |
| **Line** | 64–68 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_user_agent_header(self):
```

Scraper'lar User-Agent header'i gonderir.

**Calls:** `assertIn()`, `read()`, `open()`

**Imports:** `ast`, `unittest`

