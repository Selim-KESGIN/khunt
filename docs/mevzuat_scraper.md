# mevzuat_scraper.py
**Path:** `/home/gm/_rag_system_pro/scrapers/mevzuat_scraper.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 6

---

## Imports

- `bs4.BeautifulSoup`
- `logging`
- `requests`
- `time`
- `urllib.parse.urljoin`

## Class: `MevzuatScraper`

Mevzuat.gov.tr'den mevzuat cekme scraper'i.

Rate-limited (1 istek/sn); Mevzuat.gov.tr'nin yapisi
degistiginde selector'ler guncellenmelidir.

Security:
    - User-Agent header'i gonderir.
    - SSL verification acik.
    - robots.txt'ye uyar.

**Methods:** 5

### `MevzuatScraper.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/mevzuat_scraper.py` |
| **Line** | 41–52 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, delay: float = 0) -> None:
```

**Calls:** `update()`, `Session()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`


### `MevzuatScraper.get_kanun()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/mevzuat_scraper.py` |
| **Line** | 54–96 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def get_kanun(self, kanun_no: int) -> dict[str, str] | None:
```

Kanun numarasina gore kanun metnini cek.

Args:
    kanun_no: Kanun numarasi (ornegin 1739).

Returns:
    {"doc_id", "title", "text", "date"} veya None.

**Calls:** `raise_for_status()`, `get()`, `get_text()`, `select_one()`, `BeautifulSoup()`, `error()`, `_extract_text()`, `sleep()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`


### `MevzuatScraper.search_kanunlar()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/mevzuat_scraper.py` |
| **Line** | 98–141 |
| **Type** | method |
| **Complexity** | 6  |

**Signature:**
```python
def search_kanunlar(self, keyword: str, limit: int = 5) -> list[dict[str, str]]:
```

Anahtar kelimeye gore kanun ara.

Args:
    keyword: Arama kelimesi.
    limit: Max sonuc sayisi.

Returns:
    Kanun listesi.

**Calls:** `raise_for_status()`, `get()`, `get_text()`, `BeautifulSoup()`, `error()`, `urljoin()`, `len()`, `_fetch_page_text()`, `sleep()`, `append()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`


### `MevzuatScraper._extract_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/mevzuat_scraper.py` |
| **Line** | 143–152 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `get_kanun()`, `_fetch_page_text()` |

**Signature:**
```python
def _extract_text(self, soup) -> str:
```

BeautifulSoup'dan metni cikar.

**Calls:** `find_all()`, `join()`, `get_text()`, `select_one()`, `len()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`


### `MevzuatScraper._fetch_page_text()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/scrapers/mevzuat_scraper.py` |
| **Line** | 154–164 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `search_kanunlar()` |

**Signature:**
```python
def _fetch_page_text(self, url: str) -> str:
```

URL'den metin cek.

**Calls:** `raise_for_status()`, `get()`, `BeautifulSoup()`, `_extract_text()`, `warning()`

**Imports:** `logging`, `time`, `urllib.parse.urljoin`, `requests`, `bs4.BeautifulSoup`

