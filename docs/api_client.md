# api_client.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py`
**Functions:** 0 | **Classes:** 1
**Chunks:** 29

---

## Imports

- `datetime`
- `dateutil.parser.parse`
- `decimal`
- `enum.Enum`
- `json`
- `mimetypes`
- `os`
- `pydantic.SecretStr`
- `rag_api_client.api_response.ApiResponse`
- `rag_api_client.api_response.T`
- `rag_api_client.configuration.Configuration`
- `rag_api_client.exceptions.ApiException`
- `rag_api_client.exceptions.ApiValueError`
- `rag_api_client.models`
- `rag_api_client.rest`
- `re`
- `tempfile`
- `urllib.parse.quote`
- `uuid`

## Class: `ApiClient`

Generic API client for OpenAPI client library builds.

OpenAPI generic API client. This client handles the client-
server communication, and is invariant across implementations. Specifics of
the methods and models for each application are generated from the OpenAPI
templates.

:param configuration: .Configuration object for this client
:param header_name: a header to pass when making calls to the API.
:param header_value: a header value to pass when making calls to
    the API.
:param cookie: a

**Methods:** 28

### `ApiClient.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 67–86 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `get_default()`, `RESTClientObject()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__enter__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 88–89 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __enter__(self):
```

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__exit__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 91–92 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def __exit__(self, exc_type, exc_value, traceback):
```

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.user_agent()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 95–97 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def user_agent(self):
```

User agent for this API client

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.user_agent()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 100–101 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def user_agent(self, value):
```

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.set_default_header()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 103–104 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def set_default_header(self, header_name, header_value):
```

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.get_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 110–121 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `get_default_copy()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def get_default(cls):
```

Return new instance of ApiClient.

This method returns newly created, based on default constructor,
object of ApiClient class or returns a copy of default
ApiClient.

:return: The ApiClient object.

**Calls:** `ApiClient()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.set_default()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 124–131 |
| **Type** | method |
| **Complexity** | 1  |

**Signature:**
```python
def set_default(cls, default):
```

Set default instance of ApiClient.

It stores default ApiClient.

:param default: object of ApiClient.

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.param_serialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 133–239 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `_api_root_api_v1_get_serialize()`, `_root_get_serialize()`, `_feedback_endpoint_api_v1_feedback_post_serialize()`, `_list_search_sources_endpoint_api_v1_search_sources_get_serialize()`, `_record_search_api_v1_search_record_post_serialize()`, `_register_source_endpoint_api_v1_search_sources_post_serialize()`, `_reload_sources_endpoint_api_v1_search_sources_reload_post_serialize()`, `_search_endpoint_api_v1_search_post_serialize()` |

**Signature:**
```python
def param_serialize(
```

Builds the HTTP request params needed by the request.
:param method: Method to call.
:param resource_path: Path to method endpoint.
:param path_params: Path parameters in the url.
:param query_params: Query parameters in the url.
:param header_params: Header parameters to be
    placed in the request header.
:param body: Request body.
:param post_params dict: Request post form parameters,
    for `application/x-www-form-urlencoded`, `multipart/form-data`.
:param auth_settings list: Auth Settings

**Calls:** `sanitize_for_serialization()`, `extend()`, `str()`, `update()`, `files_parameters()`, `replace()`, `quote()`, `parameters_to_url_query()`, `parameters_to_tuples()`, `update_params_for_auth()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.call_api()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 242–275 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `api_root_api_v1_get()`, `api_root_api_v1_get_with_http_info()`, `api_root_api_v1_get_without_preload_content()`, `root_get()`, `root_get_with_http_info()`, `root_get_without_preload_content()`, `feedback_endpoint_api_v1_feedback_post()`, `feedback_endpoint_api_v1_feedback_post_with_http_info()` |

**Signature:**
```python
def call_api(
```

Makes the HTTP request (synchronous)
:param method: Method to call.
:param url: Path to method endpoint.
:param header_params: Header parameters to be
    placed in the request header.
:param body: Request body.
:param post_params dict: Request post form parameters,
    for `application/x-www-form-urlencoded`, `multipart/form-data`.
:param _request_timeout: timeout setting for this request.
:return: RESTResponse

**Calls:** `request()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.response_deserialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 277–325 |
| **Type** | method |
| **Complexity** | 9 ⚠️ |
| **Called by** | `api_root_api_v1_get()`, `api_root_api_v1_get_with_http_info()`, `root_get()`, `root_get_with_http_info()`, `feedback_endpoint_api_v1_feedback_post()`, `feedback_endpoint_api_v1_feedback_post_with_http_info()`, `list_search_sources_endpoint_api_v1_search_sources_get()`, `list_search_sources_endpoint_api_v1_search_sources_get_with_http_info()` |

**Signature:**
```python
def response_deserialize(
```

Deserializes response into an object.
:param response_data: RESTResponse object to be deserialized.
:param response_types_map: dict of response types.
:return: ApiResponse

**Calls:** `group()`, `str()`, `get()`, `from_response()`, `ApiResponse()`, `decode()`, `isinstance()`, `search()`, `__deserialize_file()`, `deserialize()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.sanitize_for_serialization()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 327–381 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `param_serialize()`, `sanitize_for_serialization()` |

**Signature:**
```python
def sanitize_for_serialization(self, obj):
```

Builds a JSON POST object.

If obj is None, return None.
If obj is SecretStr, return obj.get_secret_value()
If obj is str, int, long, float, bool, return directly.
If obj is datetime.datetime, datetime.date
    convert to string in iso8601 format.
If obj is decimal.Decimal return string representation.
If obj is list, sanitize each element in the list.
If obj is dict, return the dict.
If obj is OpenAPI model, return the properties dict.

:param obj: The data to serialize.
:return: The serialized

**Calls:** `sanitize_for_serialization()`, `str()`, `hasattr()`, `callable()`, `items()`, `tuple()`, `isoformat()`, `get_secret_value()`, `isinstance()`, `to_dict()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.deserialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 384–414 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `response_deserialize()` |

**Signature:**
```python
def deserialize(self, response_text: str, response_type: str, content_type: str | None):
```

Deserializes response into an object.

:param response: RESTResponse object to be deserialized.
:param response_type: class literal for
    deserialized object, or string of class name.
:param content_type: content type of response.

:return: deserialized object.

**Calls:** `match()`, `loads()`, `ApiException()`, `__deserialize()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 416–463 |
| **Type** | method |
| **Complexity** | 13 ⚠️ |
| **Called by** | `deserialize()`, `__deserialize()` |

**Signature:**
```python
def __deserialize(self, data, klass):
```

Deserializes dict, list, str into an object.

:param data: dict, list or str.
:param klass: class literal, or string of class name.

:return: object.

**Calls:** `UUID()`, `group()`, `__deserialize_primitive()`, `__deserialize_date()`, `match()`, `getattr()`, `__deserialize_datetime()`, `__deserialize_object()`, `Decimal()`, `items()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.parameters_to_tuples()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 465–493 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `param_serialize()` |

**Signature:**
```python
def parameters_to_tuples(self, params, collection_formats):
```

Get parameters as list of tuples, formatting collections.

:param params: Parameters as dict or list of two-tuples
:param dict collection_formats: Parameter collection formats
:return: Parameters as list of tuples, collections formatted

**Calls:** `extend()`, `str()`, `join()`, `items()`, `isinstance()`, `append()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.parameters_to_url_query()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 495–532 |
| **Type** | method |
| **Complexity** | 11 ⚠️ |
| **Called by** | `param_serialize()` |

**Signature:**
```python
def parameters_to_url_query(self, params, collection_formats):
```

Get parameters as list of tuples, formatting collections.

:param params: Parameters as dict or list of two-tuples
:param dict collection_formats: Parameter collection formats
:return: URL query string (e.g. a=Hello%20World&b=123)

**Calls:** `extend()`, `str()`, `join()`, `items()`, `isinstance()`, `lower()`, `dumps()`, `map()`, `append()`, `quote()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.files_parameters()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 534–567 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `param_serialize()`, `files_parameters()` |

**Signature:**
```python
def files_parameters(
```

Builds form parameters.

:param files: File parameters.
:return: Form parameters with files.

**Calls:** `read()`, `extend()`, `ValueError()`, `open()`, `files_parameters()`, `items()`, `tuple()`, `isinstance()`, `append()`, `guess_type()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.select_header_accept()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 569–582 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_api_root_api_v1_get_serialize()`, `_root_get_serialize()`, `_feedback_endpoint_api_v1_feedback_post_serialize()`, `_list_search_sources_endpoint_api_v1_search_sources_get_serialize()`, `_record_search_api_v1_search_record_post_serialize()`, `_register_source_endpoint_api_v1_search_sources_post_serialize()`, `_reload_sources_endpoint_api_v1_search_sources_reload_post_serialize()`, `_search_endpoint_api_v1_search_post_serialize()` |

**Signature:**
```python
def select_header_accept(self, accepts: list[str]) -> str | None:
```

Returns `Accept` based on an array of accepts provided.

:param accepts: List of headers.
:return: Accept (e.g. application/json).

**Calls:** `search()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.select_header_content_type()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 584–597 |
| **Type** | method |
| **Complexity** | 4  |
| **Called by** | `_feedback_endpoint_api_v1_feedback_post_serialize()`, `_record_search_api_v1_search_record_post_serialize()`, `_register_source_endpoint_api_v1_search_sources_post_serialize()`, `_search_endpoint_api_v1_search_post_serialize()`, `_search_suggestions_endpoint_api_v1_search_suggestions_post_serialize()`, `_feedback_endpoint_api_v1_feedback_post_serialize()`, `_rag_chat_endpoint_api_v1_rag_chat_post_serialize()`, `_rag_endpoint_api_v1_rag_post_serialize()` |

**Signature:**
```python
def select_header_content_type(self, content_types):
```

Returns `Content-Type` based on an array of content_types provided.

:param content_types: List of content-types.
:return: Content-Type (e.g. application/json).

**Calls:** `search()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.update_params_for_auth()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 599–644 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `param_serialize()` |

**Signature:**
```python
def update_params_for_auth(
```

Updates header and query params based on authentication setting.

:param headers: Header parameters dict to be updated.
:param queries: Query parameters tuple list to be updated.
:param auth_settings: Authentication setting identifiers list.
:resource_path: A string representation of the HTTP request resource path.
:method: A string representation of the HTTP request method.
:body: A object representing the body of the HTTP request.
The object type is the return value of sanitize_for_serializati

**Calls:** `auth_settings()`, `_apply_auth_params()`, `get()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient._apply_auth_params()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 646–675 |
| **Type** | method |
| **Complexity** | 5  |
| **Called by** | `update_params_for_auth()` |

**Signature:**
```python
def _apply_auth_params(
```

Updates the request parameters based on a single auth_setting

:param headers: Header parameters dict to be updated.
:param queries: Query parameters tuple list to be updated.
:resource_path: A string representation of the HTTP request resource path.
:method: A string representation of the HTTP request method.
:body: A object representing the body of the HTTP request.
The object type is the return value of sanitize_for_serialization().
:param auth_setting: auth settings for the endpoint

**Calls:** `append()`, `ApiValueError()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_file()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 677–708 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `response_deserialize()` |

**Signature:**
```python
def __deserialize_file(self, response):
```

Deserializes body to file

Saves response body into a file in a temporary folder,
using the filename from the `Content-Disposition` header if provided.

handle file downloading
save response body into a tmp file and return the instance

:param response:  RESTResponse.
:return: file path.

**Calls:** `write()`, `group()`, `close()`, `mkstemp()`, `get()`, `join()`, `remove()`, `open()`, `dirname()`, `search()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_primitive()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 710–723 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__deserialize()` |

**Signature:**
```python
def __deserialize_primitive(self, data, klass):
```

Deserializes string to primitive type.

:param data: str.
:param klass: class literal.

:return: int, long, float, str, bool.

**Calls:** `str()`, `klass()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_object()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 725–730 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__deserialize()` |

**Signature:**
```python
def __deserialize_object(self, value):
```

Return an original value.

:return: object.

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_date()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 732–746 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__deserialize()` |

**Signature:**
```python
def __deserialize_date(self, string):
```

Deserializes string to date.

:param string: str.
:return: date.

**Calls:** `date()`, `parse()`, `ApiException()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_datetime()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 748–767 |
| **Type** | method |
| **Complexity** | 3  |
| **Called by** | `__deserialize()` |

**Signature:**
```python
def __deserialize_datetime(self, string):
```

Deserializes string to datetime.

The string should be in iso8601 datetime format.

:param string: str.
:return: datetime.

**Calls:** `parse()`, `ApiException()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_enum()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 769–785 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__deserialize()` |

**Signature:**
```python
def __deserialize_enum(self, data, klass):
```

Deserializes primitive type to enum.

:param data: primitive type.
:param klass: class literal.
:return: enum value.

**Calls:** `ApiException()`, `klass()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`


### `ApiClient.__deserialize_model()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/api_client.py` |
| **Line** | 787–795 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__deserialize()` |

**Signature:**
```python
def __deserialize_model(self, data, klass):
```

Deserializes list or dict to model.

:param data: dict, list.
:param klass: class literal.
:return: model object.

**Calls:** `from_dict()`

**Imports:** `datetime`, `decimal`, `json`, `mimetypes`, `os`, `re`, `tempfile`, `uuid`

