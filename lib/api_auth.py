"""
API Authentication — Faz 16 (Güçlendirilmiş) + Token Blacklist.
API key tabanlı kimlik doğrulama + JWT + rate limiting + token blacklist.

Kullanim (server.py'de):
    from api_auth import AuthMiddleware, require_auth
    app.add_middleware(AuthMiddleware)
    # veya endpoint bazında:
    @app.get("/protected")
    @require_auth
    async def protected():
        ...

API key'leri:
  - Ortam degiskeni: CODE_RAG_API_KEY
  - Header: X-API-Key: <key>
  - Query: ?api_key=<key>

JWT:
  - Header: Authorization: Bearer <token>
  - generate_jwt_token() ile token uret
  - JWT_SECRET ortam degiskeni ile imzalanir

Token Blacklist:
  - blackit_token() ile token'ı kara listeye al
  - logout() endpoint'i ile session sonlandırma
  - Redis varsa Redis, yoksa in-memory blacklist kullanilir

Rate Limiting:
  - Varsayilan: 100 istek / dakika / IP
  - Ortam degiskeni: RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW
"""

import hashlib
import logging
import os
import time
from collections import defaultdict
from typing import Any, Callable, Dict, Optional

from fastapi import FastAPI, Request
from logging_config import audit_log
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse, Response

logger = logging.getLogger("auth")

# Varsayilan API key — ortam degiskeninden veya sabit
DEFAULT_API_KEY = os.getenv("CODE_RAG_API_KEY", "code-rag-pro-dev-key")

# JWT ayarlari
JWT_SECRET = os.getenv("JWT_SECRET", "code-rag-pro-jwt-secret-change-in-production")
JWT_ALGORITHM = "HS256"
JWT_EXPIRATION_MINUTES = int(os.getenv("JWT_EXPIRATION_MINUTES", "60"))

# Rate Limiting ayarlari
RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "100"))
RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "60"))  # saniye

# Per-endpoint rate limits (daha hassas kontrol)
ENDPOINT_RATE_LIMITS: Dict[str, tuple[int, int]] = {
    "/api/v1/search": (30, 60),  # 30 istek / dakika
    "/api/v1/ask": (10, 60),  # 10 istek / dakika
    "/api/v1/validate": (20, 60),  # 20 istek / dakika
}

# Auth gerektirmeyen yollar
PUBLIC_PATHS = {
    "/docs",
    "/openapi.json",
    "/redoc",
    "/api/v1/health",
    "/api/v1/status",
    "/api/v1/stats",
    "/api/v1/metrics",
    "/api/v1/patterns",
    "/api/v1/arch",
    "/api/v1/depgraph",
    "/api/v1/domain",
    "/api/v1/rules",
    "/api/v1/autodoc",
    "/api/v1/insights",
    "/api/v1/review",
    "/api/v1/bugs",
    "/api/v1/dashboard",
    "/api/v1/predict",
    "/api/v1/report",
    "/api/v1/benchmark",
    "/api/v1/trend",
    "/api/v1/enrich",
    "/api/v1/refactor",
    "/api/v1/testgen",
    "/api/v1/standards",
    "/api/v1/resource",
    "/api/v1/perf",
    "/api/v1/history",
    "/api/v1/profiles",
    "/api/v1/advisor",
    "/api/v1/features",
    "/api/v1/clones",
    "/api/v1/prompts",
    "/api/v1/xref",
    "/api/v1/git",
    "/api/v1/owasp",
    "/api/v1/cfg",
    "/api/v1/chain",
    "/api/v1/smart-risk",
    "/api/v1/analyze",
    "/metrics",
}

# Rate limiting — in-memory LRU + per-endpoint
_rate_limit_store: Dict[str, list[float]] = defaultdict(list)


def _check_rate_limit(ip: str, path: str = "") -> tuple[int, bool, str]:
    """Rate limit kontrolu. (sayi, limit aşıldı, limit anahtari) dondurur."""
    now = time.time()
    # Per-endpoint limit var mı?
    ep_limit = ENDPOINT_RATE_LIMITS.get(path)
    if ep_limit:
        limit, window = ep_limit
        key = f"{ip}:{path}"
    else:
        limit, window = RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW
        key = ip
    window_start = now - window

    # Eski istekleri temizle
    _rate_limit_store[key] = [t for t in _rate_limit_store[key] if t > window_start]

    count = len(_rate_limit_store[key])
    if count >= limit:
        return (count, True, key)

    _rate_limit_store[key].append(now)
    return (count + 1, False, key)


def _sanitize_key(key: str) -> str:
    """API key'i hash'le — loglarda asla ham key gorunmesin."""
    return hashlib.sha256(key.encode()).hexdigest()[:16]


class AuthMiddleware(BaseHTTPMiddleware):
    """API key doğrulama + rate limiting middleware'i.

    Public endpoint'leri atlar, digerlerinde API key kontrolu yapar
    ve rate limiting uygular.
    """

    def __init__(
        self,
        app: FastAPI,
        api_key: Optional[str] = None,
        rate_limit_enabled: bool = True,
    ):
        super().__init__(app)
        self._api_key = api_key or DEFAULT_API_KEY
        self._rate_limit_enabled = rate_limit_enabled

    async def dispatch(
        self, request: Request, call_next: Callable[..., Any]
    ) -> Response:
        path = request.url.path
        client_ip = request.client.host if request.client else "unknown"

        # Public path'leri atla
        if any(path.startswith(p) for p in PUBLIC_PATHS):
            return await call_next(request)  # type: ignore[no-any-return]

        # Web path'leri atla
        if path.startswith("/web/"):
            return await call_next(request)  # type: ignore[no-any-return]

        # Rate limiting
        if self._rate_limit_enabled:
            count, exceeded, _ = _check_rate_limit(client_ip, path)
            # Per-endpoint limit varsa onu kullan
            ep_limit = ENDPOINT_RATE_LIMITS.get(path)
            limit_val = ep_limit[0] if ep_limit else RATE_LIMIT_REQUESTS
            window_val = ep_limit[1] if ep_limit else RATE_LIMIT_WINDOW
            if exceeded:
                logger.warning(
                    f"Rate limit exceeded: {client_ip} ({count}/{limit_val} in {window_val}s) path={path}"
                )
                return JSONResponse(
                    status_code=429,
                    content={
                        "success": False,
                        "error": "Too Many Requests",
                        "message": f"Rate limit exceeded. Max {limit_val} requests per {window_val}s.",
                        "details": {"retry_after": window_val, "path": path},
                    },
                )

        # JWT token kontrolu (once denenecek)
        jwt_token = _extract_jwt_from_request(request)
        if jwt_token:
            payload = verify_jwt_token(jwt_token)
            if payload:
                response = await call_next(request)
                audit_log("auth_success", f"API key auth from {client_ip}", client_ip)
                if self._rate_limit_enabled:
                    response.headers["X-RateLimit-Remaining"] = str(
                        max(0, limit_val - count)
                    )
                return response  # type: ignore[no-any-return]

        # API key kontrolu
        api_key = request.headers.get("X-API-Key") or request.query_params.get(
            "api_key"
        )

        if not api_key or api_key != self._api_key:
            logger.warning(f"Unauthorized access attempt from {client_ip}")
            audit_log("auth_failure", f"Invalid API key from {client_ip}", client_ip)
            return JSONResponse(
                status_code=401,
                content={
                    "error": "Unauthorized",
                    "message": (
                        "Valid API key required. Use X-API-Key header, "
                        "?api_key= query param, or Bearer JWT token."
                    ),
                },
            )

        response = await call_next(request)
        if self._rate_limit_enabled:
            response.headers["X-RateLimit-Remaining"] = str(max(0, limit_val - count))
        return response  # type: ignore[no-any-return]


def verify_api_key(request: Request) -> bool:
    """API key dogrula (endpoint decorator icin)."""
    api_key = request.headers.get("X-API-Key") or request.query_params.get("api_key")
    return api_key == DEFAULT_API_KEY


def rotate_api_key() -> str:
    """Yeni API key uret ve eski key'i devre disi birak.

    Returns:
        Yeni API key (ham — asla loglamayin!)
    """
    import secrets

    global DEFAULT_API_KEY
    new_key = f"code-rag-pro-{secrets.token_urlsafe(32)}"
    DEFAULT_API_KEY = new_key
    logger.info("API key rotated successfully")
    audit_log("config_change", "API key rotated", "api_auth")
    return new_key


# ---------------------------------------------------------------------------
# JWT Functions
# ---------------------------------------------------------------------------


def generate_jwt_token(
    subject: str, extra_claims: Optional[Dict[str, Any]] = None
) -> str:
    """JWT token uret.

    Args:
        subject: Token'in sahibi (kullanici adi, ID vb.)
        extra_claims: Ek claim'ler (role, permissions vb.)

    Returns:
        Imzali JWT token string.

    Example:
        token = generate_jwt_token("user123", {"role": "admin"})
    """
    import jwt

    now = time.time()
    payload = {
        "sub": subject,
        "iat": now,
        "exp": now + JWT_EXPIRATION_MINUTES * 60,
    }
    if extra_claims:
        payload.update(extra_claims)
    return str(jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM))


def verify_jwt_token(token: str) -> Optional[Dict[str, Any]]:
    """JWT token'i dogrula.

    Args:
        token: Imzali JWT token string.

    Returns:
        Dogrulandiysa payload dict, basarisizsa None.
    """
    import jwt

    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        logger.warning("JWT token expired")
        return None
    except jwt.InvalidTokenError as e:
        logger.warning(f"Invalid JWT token: {e}")
        return None


def _extract_jwt_from_request(request: Request) -> Optional[str]:
    """Request'ten JWT token'ı cek.

    Args:
        request: FastAPI Request objesi.

    Returns:
        Token string veya None.
    """
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        return auth_header[7:]
    return None


# ---------------------------------------------------------------------------
# Token Blacklist — Redis destekli (in-memory fallback)
# ---------------------------------------------------------------------------

_redis_client: Optional[Any] = None
_in_memory_blacklist: Dict[str, float] = {}  # token_hash -> expiry_time


def _get_redis_client() -> Optional[Any]:
    """Redis baglantisi al. Baglanti yoksa None dondurur."""
    global _redis_client
    if _redis_client is not None:
        return _redis_client
    try:
        import redis

        redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
        _redis_client = redis.from_url(redis_url, decode_responses=True)
        _redis_client.ping()
        return _redis_client
    except Exception:
        _redis_client = None  # Redis yok, in-memory kullan
        return None


def blacklist_token(token: str, ttl: Optional[int] = None) -> None:
    """JWT token'ı kara listeye al (logout).

    Args:
        token: Kara listeye alinacak JWT token.
        ttl: Blacklist sure (saniye). None ise token'in kalan expiry suresi kullanilir.
    """
    import jwt

    token_hash = hashlib.sha256(token.encode()).hexdigest()
    try:
        payload = jwt.decode(
            token,
            JWT_SECRET,
            algorithms=[JWT_ALGORITHM],
            options={"verify_signature": True},
        )
        exp = payload.get("exp", 0)
        now = time.time()
        remaining = max(int(exp - now), 60)
        ttl = ttl or remaining
    except jwt.InvalidTokenError as e:
        logger.debug(
            f"Invalid JWT token structure during blacklisting: {e}", exc_info=True
        )
        ttl = ttl or 3600

    r = _get_redis_client()
    if r is not None:
        try:
            r.setex(f"blacklist:{token_hash}", ttl, "1")
        except Exception as e:
            logger.debug(
                f"Redis setex operation failed, falling back to in-memory blacklist array: {e}",
                exc_info=True,
            )
            _in_memory_blacklist[token_hash] = time.time() + ttl
    else:
        _in_memory_blacklist[token_hash] = time.time() + ttl
    audit_log("token_blacklist", f"Token blacklisted (TTL: {ttl}s)", "api_auth")


def is_token_blacklisted(token: str) -> bool:
    """Token'in kara listede olup olmadigini kontrol et.

    Args:
        token: Kontrol edilecek JWT token.

    Returns:
        True eger token kara listedeyse, False degilde.
    """
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    r = _get_redis_client()
    if r is not None:
        try:
            return bool(r.exists(f"blacklist:{token_hash}"))
        except Exception as e:
            logger.debug(
                f"Redis blacklist check failed, falling back to in-memory: {e}"
            )
    # In-memory fallback
    now = time.time()
    expiry = _in_memory_blacklist.pop(token_hash, 0)
    if expiry and expiry > now:
        _in_memory_blacklist[token_hash] = expiry
        return True
    return False


def _cleanup_expired_blacklist() -> None:
    """In-memory blacklist'te suren dolmus token'ları temizle."""
    now = time.time()
    expired = [k for k, v in _in_memory_blacklist.items() if v <= now]
    for k in expired:
        del _in_memory_blacklist[k]
