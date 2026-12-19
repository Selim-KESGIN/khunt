# exceptions.py
**Path:** `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py`
**Functions:** 1 | **Classes:** 13
**Chunks:** 21

---

## Imports

- `typing.Any`
- `typing.Self`

## Functions

### `render_path()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 209–217 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()` |

**Signature:**
```python
def render_path(path_to_item):
```

Returns a string representation of a path

**Calls:** `isinstance()`

**Imports:** `typing.Any`, `typing.Self`


## Class: `ApiAttributeError`

**Methods:** 1

### `ApiAttributeError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 68–83 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, msg, path_to_item=None) -> None:
```

Raised when an attribute reference or assignment fails.

Args:
    msg (str): the exception message

Keyword Args:
    path_to_item (None/list) the path to the exception in the
        received_data dict

**Calls:** `super()`, `render_path()`, `__init__()`

**Imports:** `typing.Any`, `typing.Self`


## Class: `ApiException`

**Methods:** 3

### `ApiException.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 105–130 |
| **Type** | method |
| **Complexity** | 6  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(
```

**Calls:** `decode()`

**Imports:** `typing.Any`, `typing.Self`


### `ApiException.from_response()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 133–161 |
| **Type** | method |
| **Complexity** | 8 ⚠️ |
| **Called by** | `response_deserialize()` |

**Signature:**
```python
def from_response(
```

**Calls:** `UnprocessableEntityException()`, `ConflictException()`, `ApiException()`, `ServiceException()`, `BadRequestException()`, `NotFoundException()`, `UnauthorizedException()`, `ForbiddenException()`

**Imports:** `typing.Any`, `typing.Self`


### `ApiException.__str__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 163–176 |
| **Type** | method |
| **Complexity** | 4  |

**Signature:**
```python
def __str__(self):
```

Custom error messages for exception

**Imports:** `typing.Any`, `typing.Self`


## Class: `ApiKeyError`

**Methods:** 1

### `ApiKeyError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 87–100 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, msg, path_to_item=None) -> None:
```

Args:
    msg (str): the exception message

Keyword Args:
    path_to_item (None/list) the path to the exception in the
        received_data dict

**Calls:** `super()`, `render_path()`, `__init__()`

**Imports:** `typing.Any`, `typing.Self`


## Class: `ApiTypeError`

**Methods:** 1

### `ApiTypeError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 21–46 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, msg, path_to_item=None, valid_classes=None,
```

Raises an exception for TypeErrors

Args:
    msg (str): the exception message

Keyword Args:
    path_to_item (list): a list of keys an indices to get to the
                         current_item
                         None if unset
    valid_classes (tuple): the primitive classes that current item
                           should be an instance of
                           None if unset
    key_type (bool): False if our value is a value in a dict
                     True if it is a key in

**Calls:** `super()`, `render_path()`, `__init__()`

**Imports:** `typing.Any`, `typing.Self`


## Class: `ApiValueError`

**Methods:** 1

### `ApiValueError.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/clients/python/rag_api_client/exceptions.py` |
| **Line** | 50–64 |
| **Type** | method |
| **Complexity** | 2  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, msg, path_to_item=None) -> None:
```

Args:
    msg (str): the exception message

Keyword Args:
    path_to_item (list) the path to the exception in the
        received_data dict. None if unset

**Calls:** `super()`, `render_path()`, `__init__()`

**Imports:** `typing.Any`, `typing.Self`


## Class: `BadRequestException`

**Methods:** 0

## Class: `ConflictException`

Exception for HTTP 409 Conflict.

**Methods:** 0

## Class: `ForbiddenException`

**Methods:** 0

## Class: `NotFoundException`

**Methods:** 0

## Class: `OpenApiException`

The base exception class for all OpenAPIExceptions

**Methods:** 0

## Class: `ServiceException`

**Methods:** 0

## Class: `UnauthorizedException`

**Methods:** 0

## Class: `UnprocessableEntityException`

Exception for HTTP 422 Unprocessable Entity.

**Methods:** 0
