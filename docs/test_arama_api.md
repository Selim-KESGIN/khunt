# test_arama_api.py
**Path:** `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 10

---

## Imports

- `rag_api_client.api.arama_api.AramaApi`
- `unittest`

## Class: `TestAramaApi`

AramaApi unit test stubs

**Methods:** 9

### `TestAramaApi.setUp()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 22–23 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def setUp(self) -> None:
```

**Calls:** `AramaApi()`

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.tearDown()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 25–26 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def tearDown(self) -> None:
```

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_list_search_sources_endpoint_api_v1_search_sources_get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 28–33 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_list_search_sources_endpoint_api_v1_search_sources_get(self) -> None:
```

Test case for list_search_sources_endpoint_api_v1_search_sources_get

Arama kaynaklarini listele

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_record_search_api_v1_search_record_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 35–40 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_record_search_api_v1_search_record_post(self) -> None:
```

Test case for record_search_api_v1_search_record_post

Arama kaydet (populerlik)

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_register_source_endpoint_api_v1_search_sources_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 42–47 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_register_source_endpoint_api_v1_search_sources_post(self) -> None:
```

Test case for register_source_endpoint_api_v1_search_sources_post

Yeni arama kaynagi ekle

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_reload_sources_endpoint_api_v1_search_sources_reload_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 49–54 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_reload_sources_endpoint_api_v1_search_sources_reload_post(self) -> None:
```

Test case for reload_sources_endpoint_api_v1_search_sources_reload_post

Arama kaynaklarini yeniden yukle

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_search_endpoint_api_v1_search_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 56–61 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_endpoint_api_v1_search_post(self) -> None:
```

Test case for search_endpoint_api_v1_search_post

Hibrit arama

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_search_suggestions_api_v1_search_suggestions_get()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 63–68 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_suggestions_api_v1_search_suggestions_get(self) -> None:
```

Test case for search_suggestions_api_v1_search_suggestions_get

Arama onerileri (gelismis autocomplete)

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`


### `TestAramaApi.test_search_suggestions_endpoint_api_v1_search_suggestions_post()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/test/test_arama_api.py` |
| **Line** | 70–75 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def test_search_suggestions_endpoint_api_v1_search_suggestions_post(self) -> None:
```

Test case for search_suggestions_endpoint_api_v1_search_suggestions_post

Arama Onerileri (Did you mean?)

**Imports:** `unittest`, `rag_api_client.api.arama_api.AramaApi`

