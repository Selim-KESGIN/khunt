# rbac.py
**Path:** `/home/gm/_rag_system_pro/api/security/rbac.py`
**Functions:** 3 | **Classes:** 1
**Chunks:** 5

---

## Imports

- `base64`
- `fastapi.Depends`
- `fastapi.HTTPException`
- `fastapi.security.HTTPAuthorizationCredentials`
- `fastapi.security.HTTPBearer`
- `json`

## Functions

### `decode_dummy_token()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/security/rbac.py` |
| **Line** | 15–30 |
| **Type** | function |
| **Complexity** | 3  |
| **Called by** | `get_current_user()` |

**Signature:**
```python
def decode_dummy_token(token: str) -> dict:
```

Mock JWT decoder.
Gercek senaryoda PyJWT ile decode edilmelidir.
Test amaciyla token'in base64 encoded JSON oldugunu varsayiyoruz.
Veya dogrudan tenant_id:role formatinda olabilir.

**Calls:** `decode()`, `loads()`, `b64decode()`, `split()`

**Imports:** `base64`, `json`, `fastapi.Depends`, `fastapi.HTTPException`, `fastapi.security.HTTPAuthorizationCredentials`, `fastapi.security.HTTPBearer`


### `get_current_user()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/security/rbac.py` |
| **Line** | 32–45 |
| **Type** | function |
| **Complexity** | 2  |

**Signature:**
```python
def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(security)) -> User:
```

JWT Token'dan kullanici bilgisini cikarir.

**Calls:** `User()`, `Depends()`, `decode_dummy_token()`, `get()`

**Imports:** `base64`, `json`, `fastapi.Depends`, `fastapi.HTTPException`, `fastapi.security.HTTPAuthorizationCredentials`, `fastapi.security.HTTPBearer`


### `require_tenant()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/security/rbac.py` |
| **Line** | 47–77 |
| **Type** | function |
| **Complexity** | 8 ⚠️ |
| **Called by** | `kanun_data()`, `any_data()` |

**Signature:**
```python
def require_tenant(required_tenant: str | None = None):
```

Tenant-aware RBAC decorator/dependency.

Kullanim:
    @router.get("/data")
    def get_data(user: User = Depends(require_tenant("kanun"))):
        return {"status": "authorized", "tenant": user.tenant_id}
        
    Eger required_tenant=None verilirse, herhangi bir tenant'a sahip olmak
    veya 'admin' rolune sahip olmak yeterlidir (fakat tenant izolasyonu yine de yapilir).

**Calls:** `isinstance()`, `Depends()`, `HTTPException()`

**Imports:** `base64`, `json`, `fastapi.Depends`, `fastapi.HTTPException`, `fastapi.security.HTTPAuthorizationCredentials`, `fastapi.security.HTTPBearer`


## Class: `User`

**Methods:** 1

### `User.__init__()`

| Property | Value |
|----------|-------|
| **File** | `/home/gm/_rag_system_pro/api/security/rbac.py` |
| **Line** | 10–13 |
| **Type** | method |
| **Complexity** | 1  |
| **Called by** | `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `__init__()`, `test_secrets_ttl_cache()`, `__init__()` |

**Signature:**
```python
def __init__(self, user_id: str, tenant_id: str, roles: list[str]):
```

**Imports:** `base64`, `json`, `fastapi.Depends`, `fastapi.HTTPException`, `fastapi.security.HTTPAuthorizationCredentials`, `fastapi.security.HTTPBearer`

