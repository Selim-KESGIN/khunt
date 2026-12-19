# rest.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py`
**Functions:** 1 | **Classes:** 2
**Chunks:** 10

---

## Imports

- `io`
- `json`
- `rag_api_client.exceptions.ApiException`
- `rag_api_client.exceptions.ApiValueError`
- `re`
- `ssl`
- `urllib3`
- `urllib3.contrib.socks.SOCKSProxyManager`

## Functions

### `is_socks_proxy_url()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 26–33 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `__init__()` |

**Signature:**
```python
def is_socks_proxy_url(url):
```

**Calls:** `len()`, `lower()`, `split()`

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


## Class: `RESTClientObject`

**Methods:** 2

### `RESTClientObject.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 65–116 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, configuration) -> None:
```

**Calls:** `SOCKSProxyManager()`, `is_socks_proxy_url()`, `ProxyManager()`, `PoolManager()`

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


### `RESTClientObject.request()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 118–261 |
| **Type** | method |
| **Complexity** | 20 ⚠️ |
| **Called by** | `request()`, `call_api()` |

**Signature:**
```python
def request(
```

Perform requests.

:param method: http request method
:param url: http request url
:param headers: http request headers
:param body: request json body, for `application/json`
:param post_params: request post parameters,
                    `application/x-www-form-urlencoded`
                    and `multipart/form-data`
:param _request_timeout: timeout setting for this request. If one
                         number provided, it will be total request
                         timeout. It can also

**Calls:** `str()`, `type()`, `get()`, `join()`, `ApiException()`, `upper()`, `Timeout()`, `isinstance()`, `RESTResponse()`, `request()`

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


## Class: `RESTResponse`

**Methods:** 5

### `RESTResponse.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 38–42 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, resp) -> None:
```

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


### `RESTResponse.read()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 44–47 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `bundle()`, `_parallel_file_worker()`, `setUpClass()`, `setUpClass()`, `setUpClass()`, `test_env_example_has_pool_vars()`, `setUpClass()`, `_read()` |

**Signature:**
```python
def read(self):
```

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


### `RESTResponse.headers()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 50–52 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def headers(self):
```

Returns a dictionary of response headers.

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


### `RESTResponse.getheaders()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 54–56 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def getheaders(self):
```

Returns a dictionary of the response headers; use ``headers`` instead.

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`


### `RESTResponse.getheader()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/rest.py` |
| **Line** | 58–60 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def getheader(self, name, default=None):
```

Returns a given response header; use ``headers.get()`` instead.

**Calls:** `get()`

**Imports:** `io`, `json`, `re`, `ssl`, `urllib3`, `rag_api_client.exceptions.ApiException`, `rag_api_client.exceptions.ApiValueError`, `urllib3.contrib.socks.SOCKSProxyManager`

