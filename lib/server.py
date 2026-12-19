#!/usr/bin/env python3
"""
Code-RAG Pro API Server — FastAPI REST API.
IDE/CI entegrasyonu icin tum analiz endpoint'leri.

Endpoint'ler:
  GET  /api/v1/health            Saglik kontrolu
  POST /api/v1/search             Kod ara
  POST /api/v1/ask                RAG (ara + LLM)
  GET  /api/v1/xref/who_calls     Cross-reference
  GET  /api/v1/xref/who_imports
  GET  /api/v1/insights/summary   Kod kalitesi
  GET  /api/v1/insights/hotspots
  GET  /api/v1/review/function    Kod review
  GET  /api/v1/review/all
  GET  /api/v1/bugs               Bug taramasi
  GET  /api/v1/dashboard          Saglik dashboard'u (JSON)
  POST /api/v1/feedback           Geri bildirim (ogrenme)
  GET  /api/v1/report             Kapsamli rapor

Baslatma:
  uvicorn server:app --host 0.0.0.0 --port 8001
  veya:
  python server.py
"""

import asyncio
import logging
import os
import time
from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator, Dict, List, Optional

from config import get_config
from fastapi import (
    BackgroundTasks,
    Depends,
    FastAPI,
    Query,
    Request,
    WebSocket,
    WebSocketDisconnect,
)
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer
from metrics import get_metrics
from pydantic import BaseModel, Field
from rag_engine import RAGEngine
from services import ServiceRegistry, get_services
from tracing import create_span
from tracing import is_available as _tracing_is_available

logger = logging.getLogger("api")


def _read_version() -> str:
    """pyproject.toml'dan versiyon oku."""
    try:
        from importlib.metadata import version

        return version("code-rag-pro")
    except Exception as e:
        logger.debug(f"API version check fallback triggered: {e}", exc_info=True)
        return "9.0.0"


security_scheme = HTTPBearer(
    scheme_name="JWT Auth",
    description="JWT token ile kimlik dogrulama. API key olarak X-API-Key header veya Bearer JWT token kullanilir.",
)

_active_connections: Dict[str, WebSocket] = {}


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # OpenTelemetry tracing başlat
    from tracing import init_tracing

    otel_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT")
    init_tracing("code-rag-pro", endpoint=otel_endpoint)

    state = AppState()
    state.engine = RAGEngine()
    state.engine.load_index()
    app.state.app_state = state
    yield
    for ws in list(_active_connections.values()):
        try:
            await ws.close()
        except Exception as e:
            logger.debug(f"Active connections shutdown exception: {e}", exc_info=True)
    _active_connections.clear()


app = FastAPI(
    title="Code-RAG Pro API",
    description=(
        "AI-powered code intelligence platform. "
        "Hybrid BM25 + FAISS search, LLM RAG, bug scanning, code review, "
        "risk prediction, OWASP scanning, and more.\n\n"
        "## Quick Start\n\n"
        "- **Search:** `POST /api/v1/search` — BM25 + FAISS hybrid code search\n"
        "- **Ask:** `POST /api/v1/ask` — RAG with LLM reasoning\n"
        "- **Bugs:** `GET /api/v1/bugs` — Static bug scan summary\n"
        "- **Review:** `GET /api/v1/review/function?name=foo` — Code review\n\n"
        "## Authentication\n\n"
        "Use `X-API-Key` header or JWT Bearer token.\n\n"
        "## Rate Limiting\n\n"
        "- `/api/v1/search`: 30 req/min\n"
        "- `/api/v1/ask`: 10 req/min\n"
        "- Default: 60 req/min\n"
    ),
    version=_read_version(),
    security=[{"security_scheme": None}],
    lifespan=lifespan,
    contact={"name": "Code-RAG Pro", "url": "https://github.com/code-rag-pro"},
    license_info={"name": "MIT"},
    docs_url="/docs",
    redoc_url="/redoc",
)

app.openapi_tags = [
    {"name": "Health", "description": "Saglik kontrolu"},
    {"name": "Search", "description": "Kod arama ve RAG sorgulari"},
    {"name": "Analysis", "description": "Kod analizi, bug taramasi, review"},
    {"name": "Projects", "description": "Proje yonetimi"},
    {"name": "WebSocket", "description": "Real-time analiz"},
]

# Production mode: hata mesajlarinda stack trace sızıntısını engelle
_PRODUCTION = os.getenv("CODE_RAG_ENV", "development") == "production"


class APIException(Exception):
    """Standard hata formatı — tutarlı error response."""

    def __init__(
        self,
        status_code: int,
        error: str,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.error = error
        self.message = message
        self.details = details


@app.exception_handler(APIException)
async def _api_error_handler(request: Request, exc: APIException) -> JSONResponse:
    """Standard APIException handler."""
    content: Dict[str, Any] = {
        "success": False,
        "error": exc.error,
        "message": exc.message,
    }
    if exc.details:
        content["details"] = exc.details
    return JSONResponse(status_code=exc.status_code, content=content)


@app.exception_handler(RequestValidationError)
async def _validation_error_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Pydantic v2 validation hata formatı."""
    errors = []
    for err in exc.errors():
        errors.append(
            {
                "field": ".".join(str(loc) for loc in err.get("loc", [])),
                "message": err.get("msg", ""),
                "type": err.get("type", ""),
            }
        )
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": "Validation Error",
            "message": "Istek gecersiz",
            "details": {"validation_errors": errors},
        },
    )


@app.exception_handler(Exception)
async def _global_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Her modda hata yakalar; production'da detay gizler."""
    logger.error("Unhandled exception: %s", exc, exc_info=True)
    if _PRODUCTION:
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "Internal Server Error",
                "message": "Bir hata olustu. Detaylar loglarda.",
            },
        )
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal Server Error",
            "message": str(exc),
        },
    )


# CORS — Gelistirme modunda genis, production'da daraltin
_CORS_DEFAULT = (
    "http://localhost,http://127.0.0.1,http://localhost:3000,http://localhost:8000"
)
_cors_origins = os.getenv("CORS_ORIGINS", _CORS_DEFAULT).split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
)


# Prometheus Metrics Middleware
@app.middleware("http")
async def metrics_middleware(request: Request, call_next: Any) -> Any:
    metrics = get_metrics()
    metrics.record_request(request.url.path)
    start = time.time()
    try:
        response = await call_next(request)
        duration = time.time() - start
        metrics.record_duration(duration)
        return response
    except Exception as e:
        logger.debug(f"Metrics collection error: {e}", exc_info=True)
        metrics.record_error()
        raise


# Faz 16: API auth middleware (public endpoints skipped)
from api_auth import AuthMiddleware  # noqa: E402 — circular import oneng

app.add_middleware(AuthMiddleware)  # type: ignore[arg-type]

# Faz 13: Web routes
from web_routes import web  # noqa: E402 — circular import oneng

app.include_router(web)


class AppState:
    """Application state — FastAPI app.state ile yonetilir."""

    def __init__(self) -> None:
        self.engine: Optional[RAGEngine] = None
        self.start_time = time.time()


def get_app_state() -> AppState:
    return app.state.app_state  # type: ignore[no-any-return]


def get_engine(state: AppState = Depends(get_app_state)) -> RAGEngine:
    engine = state.engine
    if engine is None:
        raise RuntimeError("RAG engine not initialized")
    return engine


def get_svs() -> ServiceRegistry:
    """FastAPI Depends ile ServiceRegistry enjeksiyonu (FAZ 4.1)."""
    return get_services()


# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------


class SearchRequest(BaseModel):
    query: str
    top_k: int = Field(default=10, ge=1, le=50)
    method: str = Field(default="hybrid", pattern="^(hybrid|vector|bm25)$")
    language: Optional[str] = None


class AskRequest(BaseModel):
    query: str
    top_k: int = Field(default=8, ge=1, le=20)
    language: Optional[str] = None


class FeedbackRequest(BaseModel):
    file: str
    line: int = 0
    useful: bool = True


class SearchResult(BaseModel):
    score: float
    file: str
    start_line: int
    text: str
    language: str = ""
    function_name: str = ""


class SearchResponse(BaseModel):
    success: bool
    query: str
    results: List[SearchResult]
    total: int
    method: str
    elapsed_ms: float


class HealthResponse(BaseModel):
    status: str
    uptime_seconds: float
    index_loaded: bool
    chunk_count: int


class XRefResponse(BaseModel):
    success: bool
    function: str
    results: List[Dict[str, Any]]
    count: int


class InsightsSummaryResponse(BaseModel):
    success: bool
    summary: Dict[str, Any]


class InsightsHotspotsResponse(BaseModel):
    success: bool
    hotspots: List[Dict[str, Any]]


class ReviewResponse(BaseModel):
    success: bool
    review: Dict[str, Any]


class BugsResponse(BaseModel):
    success: bool
    bugs: Dict[str, Any]


class DashboardResponse(BaseModel):
    success: bool
    dashboard: Dict[str, Any]


class FeedbackResponse(BaseModel):
    success: bool
    total_feedback: int


class ReportResponse(BaseModel):
    success: bool
    report: Dict[str, Any]


class PredictResponse(BaseModel):
    success: bool
    prediction: Dict[str, Any]


class ValidateResponse(BaseModel):
    success: bool
    validation: Dict[str, Any]


class TrendResponse(BaseModel):
    success: bool
    trend: Dict[str, Any]


class EnrichResponse(BaseModel):
    success: bool
    context: Dict[str, Any]


class AnalyzeResponse(BaseModel):
    success: bool
    result: Dict[str, Any]


class ChainResponse(BaseModel):
    success: bool
    function: str
    rule_findings: List[Dict[str, Any]]


class SmartRiskResponse(BaseModel):
    success: bool
    risk: Dict[str, Any]


class BenchmarkResponse(BaseModel):
    success: bool
    result: Dict[str, Any]
    trend: Dict[str, Any]


class FeaturesResponse(BaseModel):
    success: bool
    detected: Dict[str, Any]
    comparison: List[Dict[str, Any]]


class ClonesResponse(BaseModel):
    success: bool
    clones: Dict[str, Any]


class GitHotspotsResponse(BaseModel):
    success: bool
    hotspots: List[Dict[str, Any]]


class OwaspResponse(BaseModel):
    success: bool
    findings: Dict[str, Any]


class PromptsResponse(BaseModel):
    success: bool
    templates: List[str]


class DataFlowResponse(BaseModel):
    success: bool
    analysis: Dict[str, Any]


class ProjectResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------


@app.get(
    "/api/v1/health",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Saglik kontrolu",
    description="Uygulama saglik durumunu, LLM, Redis ve Tracing durumunu dondurur.",
)
async def health(state: AppState = Depends(get_app_state)) -> dict[str, Any]:
    engine = state.engine
    if engine is not None:
        count = engine.retriever.store.count
        index_loaded = count > 0
    else:
        count = 0
        index_loaded = False

    # LLM durumu
    llm_status: Dict[str, Any] = {"available": False}
    try:
        from llm_client import LLMClient

        client = LLMClient()
        llm_status["available"] = client.is_available
        llm_status["circuit_state"] = client.circuit_state
        llm_status["base_url"] = client._llm_config.base_url  # type: ignore[attr-defined]
    except Exception as e:
        llm_status["error"] = str(e)[:200]

    # Redis durumu
    redis_status: Dict[str, Any] = {"available": False}
    try:
        import redis

        redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
        r = redis.from_url(redis_url, decode_responses=True, socket_timeout=2)
        r.ping()
        redis_status["available"] = True
        redis_status["url"] = redis_url
        redis_status["info"] = r.info("server").get("redis_version", "unknown")  # type: ignore[union-attr]
    except Exception as e:
        redis_status["error"] = str(e)[:200]

    return {
        "status": "ok",
        "uptime_seconds": round(time.time() - state.start_time, 1),
        "index_loaded": index_loaded,
        "chunk_count": count,
        "llm": llm_status,
        "redis": redis_status,
        "tracing": {
            "available": _tracing_is_available(),
        },
    }


@app.get(
    "/metrics",
    tags=["Health"],
    summary="Prometheus metrikleri",
    description="Prometheus uyumlu metrikler — text/plain formatinda.",
)
async def prometheus_metrics(state: AppState = Depends(get_app_state)) -> Any:
    """Prometheus uyumlu metrikler — text/plain formatinda."""
    metrics = get_metrics()
    engine = state.engine
    if engine and engine.retriever.store:
        metrics.set_index_size(engine.retriever.store.count)
    if engine and hasattr(engine.retriever, "_query_cache"):
        cs = engine.retriever._query_cache.stats
        metrics.set_cache_hit_rate(cs.get("hit_rate", 0.0))
    from fastapi.responses import PlainTextResponse

    return PlainTextResponse(
        content=metrics.get_text(), media_type="text/plain; charset=utf-8"
    )


@app.get(
    "/api/v1/metrics",
    tags=["Health"],
    summary="JSON metrikler",
    description="JSON formatinda metrikler — dashboard entegrasyonu icin.",
)
async def api_metrics(state: AppState = Depends(get_app_state)) -> Dict[str, Any]:
    """JSON formatinda metrikler — dashboard entegrasyonu icin."""
    metrics = get_metrics()
    engine = state.engine
    if engine and engine.retriever.store:
        metrics.set_index_size(engine.retriever.store.count)
    if engine and hasattr(engine.retriever, "_query_cache"):
        cs = engine.retriever._query_cache.stats
        metrics.set_cache_hit_rate(cs.get("hit_rate", 0.0))
    return metrics.get_json()


@app.post(
    "/api/v1/search",
    response_model=SearchResponse,
    tags=["Search"],
    summary="Hybrid kod arama",
    description="BM25 + FAISS hibrit arama. method: hybrid, vector veya bm25.",
)
async def search(
    req: SearchRequest, engine: RAGEngine = Depends(get_engine)
) -> SearchResponse:
    with create_span(
        "search.query", {"query_length": len(req.query), "method": req.method}
    ):
        results, method, elapsed = engine.search(
            req.query,
            top_k=req.top_k,
            method=req.method,
            language=req.language,
        )
    items = [
        SearchResult(
            score=r.get("score", 0),
            file=r.get("file", ""),
            start_line=r.get("start_line", 0),
            text=r.get("text", "")[:500],
            language=r.get("language", ""),
            function_name=r.get("function_name", ""),
        )
        for r in results
    ]
    return SearchResponse(
        success=True,
        query=req.query,
        results=items,
        total=len(items),
        method=method,
        elapsed_ms=elapsed,
    )


@app.post(
    "/api/v1/ask",
    tags=["Search"],
    summary="RAG soru-cevap",
    description="LLM ile RAG tabanlı soru-cevap. Kod tabani uzerinden arama + LLM cevabi.",
)
async def ask(
    req: AskRequest, engine: RAGEngine = Depends(get_engine)
) -> dict[str, Any]:
    with create_span("ask.query", {"query_length": len(req.query)}):
        answer = engine.ask(req.query, top_k=req.top_k, language=req.language)
    return {"success": True, "query": req.query, "answer": answer}


@app.get(
    "/api/v1/xref/who_calls",
    response_model=XRefResponse,
    tags=["Analysis"],
    summary="Cross-reference: who calls",
    description="Bir fonksiyonu cagiran tum yerleri bulur. Query: func.",
)
async def xref_calls(
    func: str = Query(...), svcs: ServiceRegistry = Depends(get_svs)
) -> XRefResponse:
    callers = svcs.xref.who_calls(func)
    return XRefResponse(
        success=True, function=func, results=callers, count=len(callers)
    )


@app.get(
    "/api/v1/xref/who_imports",
    response_model=XRefResponse,
    tags=["Analysis"],
    summary="Cross-reference: who imports",
    description="Bir modulu import eden tum yerleri bulur. Query: module.",
)
async def xref_imports(
    module: str = Query(...), svcs: ServiceRegistry = Depends(get_svs)
) -> XRefResponse:
    importers = svcs.xref.who_imports(module)
    return XRefResponse(
        success=True, function=module, results=importers, count=len(importers)
    )


@app.get(
    "/api/v1/insights/summary",
    response_model=InsightsSummaryResponse,
    tags=["Analysis"],
    summary="Kod kalitesi ozeti",
    description="Kod tabani saglik ozeti: ortalama complexity, bug sayisi, kod kokusu.",
)
async def insights_summary(
    svcs: ServiceRegistry = Depends(get_svs),
) -> InsightsSummaryResponse:
    return InsightsSummaryResponse(success=True, summary=svcs.insights.summary())


@app.get(
    "/api/v1/insights/hotspots",
    response_model=InsightsHotspotsResponse,
    tags=["Analysis"],
    summary="Kod kalitesi hotspots",
    description="En problemli kod bolgeleri. Query: top_n (varsayilan 10).",
)
async def insights_hotspots(
    top_n: int = Query(default=10),
    svcs: ServiceRegistry = Depends(get_svs),
) -> InsightsHotspotsResponse:
    return InsightsHotspotsResponse(
        success=True, hotspots=svcs.insights.hotspots(top_n)
    )


@app.get(
    "/api/v1/review/function",
    response_model=ReviewResponse,
    tags=["Analysis"],
    summary="Kod review (fonksiyon)",
    description="Belirli bir fonksiyonun kod incelemesi. Query: func.",
)
async def review_function(
    func: str = Query(...), svcs: ServiceRegistry = Depends(get_svs)
) -> ReviewResponse:
    return ReviewResponse(success=True, review=svcs.reviewer.review_function(func))


@app.get(
    "/api/v1/review/all",
    response_model=ReviewResponse,
    tags=["Analysis"],
    summary="Kod review (tum kod tabani)",
    description="Tum fonksiyonlarin kod incelemesi.",
)
async def review_all(svcs: ServiceRegistry = Depends(get_svs)) -> ReviewResponse:
    return ReviewResponse(success=True, review=svcs.reviewer.review_all())


@app.get(
    "/api/v1/bugs",
    response_model=BugsResponse,
    tags=["Analysis"],
    summary="Bug taramasi",
    description="Statik bug taramasi ozeti: mutable default, eval, hardcoded secret.",
)
async def bugs(svcs: ServiceRegistry = Depends(get_svs)) -> BugsResponse:
    return BugsResponse(success=True, bugs=svcs.bug_scanner.summary())


@app.get(
    "/api/v1/dashboard",
    response_model=DashboardResponse,
    tags=["Analysis"],
    summary="Saglik dashboard",
    description="Kod tabani saglik dashboard: puan, bug, complexity, kokusu.",
)
async def dashboard(svcs: ServiceRegistry = Depends(get_svs)) -> DashboardResponse:
    return DashboardResponse(success=True, dashboard=svcs.dashboard.compute_score())


@app.post(
    "/api/v1/feedback",
    response_model=FeedbackResponse,
    tags=["Analysis"],
    summary="Geri bildirim",
    description="Arama sonucu icin geri bildirim (useful/not-useful). Ranker ogrenir.",
)
async def feedback(
    req: FeedbackRequest, svcs: ServiceRegistry = Depends(get_svs)
) -> FeedbackResponse:
    ranker = svcs.ranker
    ranker.record_feedback(
        {
            "file": req.file,
            "start_line": req.line,
            "language": "",
            "chunk_type": "",
            "text": "",
        },
        useful=req.useful,
    )
    return FeedbackResponse(success=True, total_feedback=ranker._total_feedback)


@app.get(
    "/api/v1/report",
    tags=["Analysis"],
    summary="Kapsamlı rapor",
    description="Kod tabani raporu. Query: fmt (json veya markdown).",
)
async def report(
    fmt: str = Query(default="json"), svcs: ServiceRegistry = Depends(get_svs)
) -> Any:
    rg = svcs.report_generator
    if fmt == "json":
        return rg.collect()
    elif fmt == "markdown":
        from fastapi.responses import PlainTextResponse

        return PlainTextResponse(rg.render_markdown(), media_type="text/markdown")
    return {"error": f"Unknown format: {fmt}"}


@app.get(
    "/api/v1/report/pdf",
    tags=["Analysis"],
    summary="PDF rapor",
    description="Professional PDF raporu — binary PDF download.",
)
async def report_pdf(svcs: ServiceRegistry = Depends(get_svs)) -> Any:
    """Professional PDF raporu — binary PDF download."""
    from fastapi.responses import Response

    gen = svcs.pdf_report_generator
    gen.collect()
    pdf_bytes = gen.to_bytes()
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=code-rag-pro-report.pdf"},
    )


# ---------------------------------------------------------------------------
# Faz 10 — New endpoints (predict, validate, trend, enrich, benchmark, chain)
# ---------------------------------------------------------------------------


# --- Predict ---
@app.get(
    "/api/v1/predict/function/{func_name}",
    response_model=PredictResponse,
    tags=["Analysis"],
    summary="Risk tahmini (fonksiyon)",
    description="Belirli bir fonksiyonun risk tahmini. Path: func_name.",
)
async def predict_function(
    func_name: str, svcs: ServiceRegistry = Depends(get_svs)
) -> PredictResponse:
    return PredictResponse(
        success=True, prediction=svcs.predictor.predict_function(func_name)
    )


@app.get(
    "/api/v1/predict/file",
    response_model=PredictResponse,
    tags=["Analysis"],
    summary="Risk tahmini (dosya)",
    description="Belirli bir dosyanin risk tahmini. Query: file_path.",
)
async def predict_file(
    file_path: str = Query(...), svcs: ServiceRegistry = Depends(get_svs)
) -> PredictResponse:
    return PredictResponse(
        success=True, prediction=svcs.predictor.predict_file(file_path)
    )


@app.get(
    "/api/v1/predict/all",
    response_model=PredictResponse,
    tags=["Analysis"],
    summary="Risk tahmini (genel)",
    description="En yuksek riskli fonksiyonlar. Query: top_n (varsayilan 10).",
)
async def predict_all(
    top_n: int = Query(default=10), svcs: ServiceRegistry = Depends(get_svs)
) -> PredictResponse:
    predictor = svcs.predictor
    return PredictResponse(
        success=True,
        prediction={
            "predictions": predictor.top_risks(top_n),
            "summary": predictor.summary(),
        },
    )


# --- Validate ---
class ValidateRequest(BaseModel):
    original_code: str
    suggested_code: str


@app.post(
    "/api/v1/validate",
    response_model=ValidateResponse,
    tags=["Analysis"],
    summary="Kod validasyonu",
    description="Orjinal kod ile onerilen kod arasinda validasyon.",
)
async def validate(
    req: ValidateRequest, svcs: ServiceRegistry = Depends(get_svs)
) -> ValidateResponse:
    return ValidateResponse(
        success=True,
        validation=svcs.validator.validate(req.original_code, req.suggested_code),
    )


# --- Trend ---
@app.get(
    "/api/v1/trend/{func_name}",
    response_model=TrendResponse,
    tags=["Analysis"],
    summary="Complexity trendi",
    description="Fonksiyonun complexity trendi. Path: func_name.",
)
async def trend(
    func_name: str, svcs: ServiceRegistry = Depends(get_svs)
) -> TrendResponse:
    return TrendResponse(
        success=True, trend=svcs.trend_analyzer.get_complexity_trend(func_name)
    )


# --- Enrich (full analyzer context) ---
@app.get(
    "/api/v1/enrich/{func_name}",
    response_model=EnrichResponse,
    tags=["Analysis"],
    summary="Gozdelendirilmis analiz",
    description="Fonksiyon icin tam gozdelendirilmis analiz konteksti. Path: func_name.",
)
async def enrich(
    func_name: str, svcs: ServiceRegistry = Depends(get_svs)
) -> EnrichResponse:
    return EnrichResponse(
        success=True, context=svcs.enriched_context.get_enriched_context(func_name)
    )


# --- Cross-Analyzer (Faz 2) ---
@app.get(
    "/api/v1/analyze/{func_name}",
    response_model=AnalyzeResponse,
    tags=["Analysis"],
    summary="Cross-analyze (fonksiyon)",
    description="Cross-analyzer ile fonksiyon analizi. Path: func_name.",
)
async def analyze_func(
    func_name: str, svcs: ServiceRegistry = Depends(get_svs)
) -> AnalyzeResponse:
    return AnalyzeResponse(success=True, result=svcs.analyzer_ctx.analyze(func_name))


@app.get(
    "/api/v1/analyze/all",
    response_model=AnalyzeResponse,
    tags=["Analysis"],
    summary="Cross-analyze (genel)",
    description="En problemli fonksiyonlar cross-analyze ile. Query: top_n.",
)
async def analyze_all(
    top_n: int = Query(default=10), svcs: ServiceRegistry = Depends(get_svs)
) -> AnalyzeResponse:
    analyzer_ctx = svcs.analyzer_ctx
    return AnalyzeResponse(
        success=True,
        result={
            "results": analyzer_ctx.analyze_all(top_n),
            "summary": analyzer_ctx.summary(),
        },
    )


# --- Rule Chain (Faz 2.2) ---
@app.get(
    "/api/v1/chain/{func_name}",
    response_model=ChainResponse,
    tags=["Analysis"],
    summary="Rule chain degerlendirme",
    description="Custom rule chain ile fonksiyon degerlendirme. Path: func_name.",
)
async def chain(
    func_name: str, svcs: ServiceRegistry = Depends(get_svs)
) -> ChainResponse:
    result = svcs.analyzer_ctx.analyze(func_name)
    findings = svcs.rule_chain.evaluate(result)
    return ChainResponse(success=True, function=func_name, rule_findings=findings)


# --- Smart Risk (Faz 2.3) ---
@app.get(
    "/api/v1/smart-risk/{func_name}",
    response_model=SmartRiskResponse,
    tags=["Analysis"],
    summary="Smart risk degerlendirme",
    description="Akıllı risk degerlendirme: rule chain + smart risk modeli. Path: func_name.",
)
async def smart_risk(
    func_name: str, svcs: ServiceRegistry = Depends(get_svs)
) -> SmartRiskResponse:
    result = svcs.analyzer_ctx.analyze(func_name)
    findings = svcs.rule_chain.evaluate(result)
    return SmartRiskResponse(
        success=True, risk=svcs.smart_risk.evaluate(result, findings)
    )


# --- Benchmark ---
@app.get(
    "/api/v1/benchmark",
    response_model=BenchmarkResponse,
    tags=["Analysis"],
    summary="Benchmark",
    description="Kod kalitesi benchmark: puan + trend.",
)
async def benchmark(svcs: ServiceRegistry = Depends(get_svs)) -> BenchmarkResponse:
    bm = svcs.benchmark
    return BenchmarkResponse(success=True, result=bm.run(), trend=bm.trend())


# --- Features ---
@app.get(
    "/api/v1/features",
    response_model=FeaturesResponse,
    tags=["Analysis"],
    summary="Feature tespiti",
    description="Feature tespiti ve karsilastirma: auth, api, crud, vb.",
)
async def features(svcs: ServiceRegistry = Depends(get_svs)) -> FeaturesResponse:
    fa = svcs.feature_analyzer
    return FeaturesResponse(
        success=True,
        detected=fa.detect_features(),
        comparison=fa.feature_comparison(),
    )


# --- Clone Detection (Faz 7) ---
@app.get(
    "/api/v1/clones",
    response_model=ClonesResponse,
    tags=["Analysis"],
    summary="Klon tespiti",
    description="Kod klon/duplikasyon tespiti. Query: min_lines (varsayilan 5).",
)
async def clones(
    min_lines: int = Query(default=5), svcs: ServiceRegistry = Depends(get_svs)
) -> ClonesResponse:
    return ClonesResponse(success=True, clones=svcs.clone_detector.summary())


# --- Self-Perfect (trigger healing) ---
async def _run_self_perfect() -> None:
    import sys
    from pathlib import Path

    proj = Path(__file__).parent
    proc = await asyncio.create_subprocess_exec(
        sys.executable,
        str(proj / "self_perfect.py"),
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    await asyncio.wait_for(proc.wait(), timeout=300)


@app.post(
    "/api/v1/self-perfect",
    tags=["Analysis"],
    summary="Self-perfect tetikle",
    description="Self-perfect iyilestirme islemini arka planda baslatir.",
)
async def trigger_self_perfect(bg: BackgroundTasks) -> dict[str, Any]:
    bg.add_task(_run_self_perfect)
    return {
        "success": True,
        "message": "Self-perfect baslatildi (arka planda calisiyor)",
    }


# --- Git Hotspots (Faz 3) ---
@app.get(
    "/api/v1/git/hotspots",
    response_model=GitHotspotsResponse,
    tags=["Analysis"],
    summary="Git hotspot'lar",
    description="Git history'ye gore en cok degisen bolgeler. Query: top_n.",
)
async def git_hotspots(
    top_n: int = Query(default=10), svcs: ServiceRegistry = Depends(get_svs)
) -> GitHotspotsResponse:
    return GitHotspotsResponse(
        success=True, hotspots=svcs.git_analytics.get_hotspot_rankings(top_n)
    )


# --- OWASP Scan (Faz 6) ---
@app.get(
    "/api/v1/owasp/scan",
    response_model=OwaspResponse,
    tags=["Analysis"],
    summary="OWASP taramasi",
    description="OWASP tabanlı guvenlik taramasi: A1-A10 kategorileri.",
)
async def owasp_scan(svcs: ServiceRegistry = Depends(get_svs)) -> OwaspResponse:
    bugs = svcs.bug_scanner.scan()
    return OwaspResponse(success=True, findings=svcs.owasp_scanner.summary(bugs))


# --- Prompt Templates (Faz 8) ---
@app.get(
    "/api/v1/prompts",
    response_model=PromptsResponse,
    tags=["Analysis"],
    summary="Prompt listesi",
    description="Mevcut prompt template'lerinin listesini dondurur.",
)
async def list_prompts(svcs: ServiceRegistry = Depends(get_svs)) -> PromptsResponse:
    return PromptsResponse(success=True, templates=svcs.prompt_engine.list_templates())


# --- DataFlow Analysis (Faz 4) ---
class DataFlowRequest(BaseModel):
    code: str


@app.post(
    "/api/v1/dataflow/analyze",
    response_model=DataFlowResponse,
    tags=["Analysis"],
    summary="Dataflow analizi",
    description="Guvensiz dataflow analizi: source → sink taint tracking.",
)
async def dataflow_analyze(req: DataFlowRequest) -> DataFlowResponse:
    from dataflow import analyze_code_security

    return DataFlowResponse(success=True, analysis=analyze_code_security(req.code))


# ---------------------------------------------------------------------------
# Faz 16 — Project Manager endpoints
# ---------------------------------------------------------------------------


class ProjectAddRequest(BaseModel):
    name: str
    path: str
    description: str = ""


@app.post(
    "/api/v1/projects",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Proje ekle",
    description="Yeni proje ekle. Body: name, path, description.",
)
async def project_add(req: ProjectAddRequest) -> ProjectResponse:
    from project_manager import get_project_manager

    return ProjectResponse(
        success=True,
        data=get_project_manager().add(req.name, req.path, req.description),
    )


@app.get(
    "/api/v1/projects",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Projeleri listele",
    description="Tum projelerin listesini dondurur.",
)
async def project_list() -> ProjectResponse:
    from project_manager import get_project_manager

    return ProjectResponse(
        success=True, data={"projects": get_project_manager().list_projects()}
    )


@app.delete(
    "/api/v1/projects/{name}",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Proje sil",
    description="Bir projeyi siler. Path: name.",
)
async def project_remove(name: str) -> ProjectResponse:
    from project_manager import get_project_manager

    return ProjectResponse(success=True, data=get_project_manager().remove(name))


@app.post(
    "/api/v1/projects/{name}/switch",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Proje degistir",
    description="Aktif projeyi degistirir. Path: name.",
)
async def project_switch(name: str) -> ProjectResponse:
    from project_manager import get_project_manager

    return ProjectResponse(success=True, data=get_project_manager().switch(name))


@app.get(
    "/api/v1/projects/current",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Aktif proje",
    description="Aktif projenin puanini ve bilgilerini dondurur.",
)
async def project_current() -> ProjectResponse:
    from project_manager import get_project_manager

    return ProjectResponse(success=True, data=get_project_manager().current_score())


@app.post(
    "/api/v1/projects/update-stats",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Proje istatistikleri guncelle",
    description="Proje istatistiklerini gunceller. Query: name (opsiyonel).",
)
async def project_update_stats(name: Optional[str] = None) -> ProjectResponse:
    from project_manager import get_project_manager

    return ProjectResponse(success=True, data=get_project_manager().update_stats(name))


@app.get(
    "/api/v1/projects/compare",
    response_model=ProjectResponse,
    tags=["Projects"],
    summary="Proje karsilastirma",
    description="Projeleri karsilastirir. Query: names (virgülle ayrilmis).",
)
async def project_compare(names: str = "") -> ProjectResponse:
    from project_manager import get_project_manager

    name_list = [n.strip() for n in names.split(",") if n.strip()] if names else None
    return ProjectResponse(success=True, data=get_project_manager().compare(name_list))


# ---------------------------------------------------------------------------
# Faz 11 — WebSocket Real-time Analysis
# ---------------------------------------------------------------------------


@app.websocket("/ws/analysis")
async def ws_analysis(websocket: WebSocket) -> None:
    """WebSocket uzerinden adim adim analiz.

    Adimlar: bug_scan, code_review, pattern_detect, complexity,
    risk_predict, git_intel, clone_detect.
    """
    await websocket.accept()
    client_id = f"{id(websocket)}"
    _active_connections[client_id] = websocket

    try:
        while True:
            data = await websocket.receive_json()
            action = data.get("action", "")

            if action == "run_analysis":
                target = data.get("target", "")
                if not isinstance(target, str) or len(target) > 500:
                    await websocket.send_json(
                        {"type": "error", "message": "Invalid target"}
                    )
                    continue
                await _run_streaming_analysis(websocket, target)
            elif action == "health_check":
                await websocket.send_json(
                    {
                        "type": "health",
                        "status": "ok",
                        "active_connections": len(_active_connections),
                    }
                )
            elif action == "cancel":
                await websocket.send_json({"type": "cancelled"})
                break
    except WebSocketDisconnect:
        pass
    finally:
        _active_connections.pop(client_id, None)


async def _streaming_code_review(target: str, svcs: ServiceRegistry) -> dict[str, Any]:
    loop = asyncio.get_event_loop()
    review = await loop.run_in_executor(
        None, lambda: svcs.reviewer.review_function(target)
    )
    if "error" not in review:
        return {"score": review["score"], "issues": review["issue_count"]}
    return {}


async def _streaming_bug_scan(target: str, svcs: ServiceRegistry) -> dict[str, Any]:
    loop = asyncio.get_event_loop()
    bs = svcs.bug_scanner
    bugs = await loop.run_in_executor(
        None, lambda: bs.scan_function(target) if target else bs.scan()[:5]
    )
    return {"bugs_found": len(bugs) if isinstance(bugs, list) else 0}


async def _streaming_pattern_detect(
    target: str, svcs: ServiceRegistry
) -> dict[str, Any]:
    try:
        loop = asyncio.get_event_loop()
        from patterns import PatternDetector

        pd = PatternDetector()
        pd.load()
        patterns = await loop.run_in_executor(None, pd.detect)
        return {"patterns_found": len(patterns)}
    except Exception as e:
        logger.debug(f"Pattern metrics retrieval failed: {e}", exc_info=True)
        return {"patterns_found": 0}


async def _streaming_complexity(target: str, svcs: ServiceRegistry) -> dict[str, Any]:
    try:
        loop = asyncio.get_event_loop()
        summary = await loop.run_in_executor(None, lambda: svcs.insights.summary())
        return {"avg_complexity": summary.get("avg_complexity", 0)}
    except Exception as e:
        logger.debug(f"Complexity metrics retrieval failed: {e}", exc_info=True)
        return {"avg_complexity": 0}


async def _streaming_risk_predict(target: str, svcs: ServiceRegistry) -> dict[str, Any]:
    try:
        loop = asyncio.get_event_loop()
        rp = svcs.predictor
        prediction = await loop.run_in_executor(
            None, lambda: rp.predict_function(target) if target else rp.top_risks(5)
        )
        return {
            "risk_level": (
                prediction.get("risk_level", "unknown")
                if isinstance(prediction, dict)
                else "multiple"
            )
        }
    except Exception as e:
        logger.debug(f"Risk level metrics retrieval failed: {e}", exc_info=True)
        return {"risk_level": "unknown"}


async def _streaming_git_intel(target: str, svcs: ServiceRegistry) -> dict[str, Any]:
    try:
        loop = asyncio.get_event_loop()
        hotspots = await loop.run_in_executor(
            None, lambda: svcs.git_analytics.get_hotspot_rankings(5)
        )
        return {"hotspots_found": len(hotspots)}
    except Exception as e:
        logger.debug(f"Hotspot metrics retrieval failed: {e}", exc_info=True)
        return {"hotspots_found": 0}


async def _streaming_clone_detect(target: str, svcs: ServiceRegistry) -> dict[str, Any]:
    try:
        loop = asyncio.get_event_loop()
        summary = await loop.run_in_executor(
            None, lambda: svcs.clone_detector.summary()
        )
        return {"clones_found": summary.get("total_clones", 0)}
    except Exception as e:
        logger.debug(f"Clone metrics retrieval failed: {e}", exc_info=True)
        return {"clones_found": 0}


_STREAMING_HANDLERS = {
    "bug_scan": _streaming_bug_scan,
    "code_review": _streaming_code_review,
    "pattern_detect": _streaming_pattern_detect,
    "complexity": _streaming_complexity,
    "risk_predict": _streaming_risk_predict,
    "git_intel": _streaming_git_intel,
    "clone_detect": _streaming_clone_detect,
}


async def _run_streaming_analysis(websocket: WebSocket, target: str) -> None:
    """Adim adim analiz yapip ilerlemeyi WebSocket uzerinden gonder."""
    svcs = get_svs()
    steps = [
        ("bug_scan", "Bug taramasi yapiliyor..."),
        ("code_review", "Kod incelemesi yapiliyor..."),
        ("pattern_detect", "Tasarim deseni tespiti..."),
        ("complexity", "Complexity analizi..."),
        ("risk_predict", "Risk tahmini..."),
        ("git_intel", "Git analizi..."),
        ("clone_detect", "Klon tespiti..."),
    ]

    for i, (step_id, message) in enumerate(steps):
        progress = round((i + 1) / len(steps) * 100)
        await websocket.send_json(
            {
                "type": "progress",
                "step": step_id,
                "message": message,
                "progress": progress,
            }
        )
        await asyncio.sleep(0.05)  # Gercek analizde burada modul cagrilir

        # Her adimda kismi sonuc gonder
        try:
            handler = _STREAMING_HANDLERS.get(step_id)
            if handler:
                data = await handler(target, svcs)
                await websocket.send_json(
                    {
                        "type": "partial_result",
                        "step": step_id,
                        "data": data,
                    }
                )
        except Exception as e:
            logger.debug(f"WebSocket analysis step failed: {e}")
            # Hata mesajında stack trace sızıntısını engelle
            await websocket.send_json(
                {
                    "type": "error",
                    "step": step_id,
                    "message": "Analiz adimi basarisiz oldu",
                }
            )

    await websocket.send_json(
        {
            "type": "complete",
            "message": "Analiz tamamlandi",
            "progress": 100,
        }
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Faz 18 — Tum CLI komutlari API endpoint'leri
# ---------------------------------------------------------------------------


# --- Response Models ---
class GenericResponse(BaseModel):
    success: bool
    data: Dict[str, Any] = Field(default_factory=dict)
    message: str = ""


class IndexRequest(BaseModel):
    path: str
    incremental: bool = False


# --- Index (POST) ---
@app.post(
    "/api/v1/index",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Kod dizini olustur",
    description="Proje dizinini FAISS + BM25 ile indexler. Body: path, incremental.",
)
async def api_index(req: IndexRequest, bg: BackgroundTasks) -> GenericResponse:
    from rag_engine import RAGEngine

    engine = RAGEngine()
    try:
        result = engine.index(req.path, incremental=req.incremental)
        engine.load_index()
        return GenericResponse(success=True, data=result)
    finally:
        engine.close()


# --- Stats (GET) ---
@app.get(
    "/api/v1/stats",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Dizin istatistikleri",
    description="Chunk, BM25, vektor sayisi gibi index metriklerini dondurur.",
)
async def api_stats() -> GenericResponse:
    from rag_engine import RAGEngine

    engine = RAGEngine()
    try:
        engine.load_index()
        stats = engine.stats()
        return GenericResponse(success=True, data=stats)
    finally:
        engine.close()


# --- Status (GET) ---
@app.get(
    "/api/v1/status",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Sistem durumu",
    description="LLM baglanti durumu, index yuklu mu, yapilandirma bilgisi.",
)
async def api_status() -> GenericResponse:
    from config import get_config
    from llm_client import LLMClient
    from rag_engine import RAGEngine

    cfg = get_config()
    client = LLMClient()
    engine = RAGEngine()
    try:
        has_index = engine.load_index()
        data = {
            "llm_available": client.is_available,
            "llm_base_url": cfg.llm.base_url,
            "llm_model": cfg.llm.model_name,
            "circuit_state": client.circuit_state,
            "index_loaded": has_index,
            "chunk_count": engine.indexer.store.count if has_index else 0,
            "project_root": str(cfg.project_root),
        }
        return GenericResponse(success=True, data=data)
    finally:
        engine.close()


# --- Patterns (GET) ---
@app.get(
    "/api/v1/patterns",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Desen tespiti",
    description="Tasarim desenleri ve anti-pattern'leri tespit eder.",
)
async def api_patterns() -> GenericResponse:
    from patterns import PatternDetector

    pd = PatternDetector()
    if not pd.load():
        return GenericResponse(success=False, message="Metadata bulunamadi")
    results = pd.detect()
    return GenericResponse(
        success=True, data={"patterns": results, "count": len(results)}
    )


# --- Refactor (GET) ---
@app.get(
    "/api/v1/refactor/{target}",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Refactoring onerileri",
    description="Bir fonksiyon veya 'all' icin refactoring onerileri. target=all tum projeyi tarar.",
)
async def api_refactor(target: str, llm: bool = False) -> GenericResponse:
    from refactor import RefactorEngine

    engine = RefactorEngine()
    if not engine.load():
        return GenericResponse(success=False, message="Metadata bulunamadi")
    if target == "all":
        suggestions = engine.analyze_all()
    else:
        suggestions = engine.analyze_with_llm(target) if llm else engine.analyze(target)
    data = [
        {
            "title": s.title,
            "severity": s.severity,
            "location": s.location,
            "effort": s.effort,
            "explanation": s.explanation,
            "before": s.before[:500],
            "after": s.after[:500],
        }
        for s in suggestions[:20]
    ]
    return GenericResponse(
        success=True, data={"suggestions": data, "count": len(suggestions)}
    )


# --- TestGen (GET) ---
@app.get(
    "/api/v1/testgen/{target}",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Test uretimi",
    description="Bir fonksiyon veya 'all' icin test sablonu uretir.",
)
async def api_testgen(target: str) -> GenericResponse:
    from testgen import TestGenerator

    tg = TestGenerator()
    if not tg.load():
        return GenericResponse(success=False, message="Metadata bulunamadi")
    if target == "all":
        import tempfile

        with tempfile.TemporaryDirectory() as tmpdir:
            saved = tg.generate_all(str(tmpdir))
            tests = {}
            for name, path in saved.items():
                try:
                    tests[name] = open(path).read()[:2000]
                except Exception as e:
                    logger.debug(
                        f"Test generation path mapping failed for {name}: {e}",
                        exc_info=True,
                    )
                    tests[name] = str(path)
            return GenericResponse(
                success=True, data={"tests": tests, "count": len(saved)}
            )
    code = tg.generate(target)
    if "not found" in code:
        return GenericResponse(success=False, message=f"Fonksiyon bulunamadi: {target}")
    return GenericResponse(success=True, data={"function": target, "test_code": code})


# --- Architecture (GET) ---
@app.get(
    "/api/v1/arch",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Mimari analizi",
    description="Katman yapisi, bagimliliklar ve mimari diagram verisi.",
)
async def api_arch(action: str = "layers") -> GenericResponse:
    from architect import ArchitectureAnalyzer

    aa = ArchitectureAnalyzer()
    if not aa.load():
        return GenericResponse(success=False, message="Metadata bulunamadi")
    if action == "layers":
        result = aa.layer_summary()
    elif action == "diagram":
        result = {"diagram": aa.diagram()}
    elif action == "dot":
        result = {"dot": aa.export_dot("/tmp/arch.dot")}
    else:
        result = aa.layer_summary()
    return GenericResponse(success=True, data=result)


# --- Standards (GET) ---
@app.get(
    "/api/v1/standards",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Kodlama standartlari",
    description="Kodlama standartlarina uygunluk kontrolu ve ihlal listesi.",
)
async def api_standards(rules: str = "", limit: int = 50) -> GenericResponse:
    from standards_checker import StandardsChecker

    checker = StandardsChecker()
    violations = checker.check_all()
    if rules:
        rule_ids = {r.strip() for r in rules.split(",")}
        violations = [v for v in violations if v.rule_id in rule_ids]
    summary = checker.summary()
    data = {
        "summary": {k: v for k, v in summary.items() if k != "top_violations"},
        "violations": [
            {
                "rule_id": v.rule_id,
                "rule_name": v.rule_name,
                "severity": v.severity,
                "file": v.file,
                "function": v.function,
                "line": v.line,
                "message": v.message,
                "suggestion": v.suggestion,
            }
            for v in violations[:limit]
        ],
        "count": len(violations),
    }
    return GenericResponse(success=True, data=data)


# --- Resource (GET) ---
@app.get(
    "/api/v1/resource",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Kaynak profili",
    description="Sistem kaynak kullanimi (RAM, CPU, thread).",
)
async def api_resource(snapshot: bool = True) -> GenericResponse:
    try:
        import psutil

        proc = psutil.Process()
        mem = proc.memory_info()
        data = {
            "rss_mb": round(mem.rss / 1024 / 1024, 1),
            "vms_mb": round(mem.vms / 1024 / 1024, 1),
            "cpu_percent": proc.cpu_percent(interval=0.1),
            "threads": proc.num_threads(),
        }
        return GenericResponse(success=True, data=data)
    except ImportError:
        return GenericResponse(success=False, message="psutil kurulu degil")


# --- Performance (GET) ---
@app.get(
    "/api/v1/perf",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Performans ve cache",
    description="Cache istatistikleri ve performans metrikleri.",
)
async def api_perf() -> GenericResponse:
    try:
        from perf_optimizer import get_cache

        cache = get_cache()
        stats = cache.stats()
        return GenericResponse(success=True, data=stats)
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- Domain Plugins (GET) ---
@app.get(
    "/api/v1/domain",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Domain plugin'leri",
    description="Domain plugin listesi ve durumlari.",
)
async def api_domain(action: str = "list", plugin: str = "") -> GenericResponse:
    from domain_plugin import get_registry

    registry = get_registry()
    try:
        from config import get_config

        registry.discover(str(get_config().project_root))
    except Exception as e:
        logger.debug(f"Server management action exception: {e}", exc_info=True)

    if action == "list":
        plugins = registry.list_plugins()
        return GenericResponse(
            success=True, data={"plugins": plugins, "count": len(plugins)}
        )
    elif action == "enable" and plugin:
        ok = registry.enable(plugin)
        return GenericResponse(
            success=ok,
            message=f"Plugin {'etkinlestirildi' if ok else 'bulunamadi'}: {plugin}",
        )
    elif action == "disable" and plugin:
        ok = registry.disable(plugin)
        return GenericResponse(
            success=ok,
            message=f"Plugin {'devre disi' if ok else 'bulunamadi'}: {plugin}",
        )
    return GenericResponse(
        success=False,
        message="Gecersiz action. Kullanim: ?action=list|enable|disable&plugin=name",
    )


# --- Auto Documentation (GET) ---
@app.get(
    "/api/v1/autodoc",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Otomatik dokumantasyon",
    description="Kod tabani icin otomatik dokumantasyon uretir.",
)
async def api_autodoc(func: str = "") -> GenericResponse:
    try:
        from autodoc import AutoDoc

        ad = AutoDoc()
        if func:
            doc = ad.generate_for_function(func)
            return GenericResponse(
                success=True, data={"function": func, "documentation": doc}
            )
        doc = ad.generate()
        return GenericResponse(success=True, data={"documentation": str(doc)[:5000]})
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- History (GET) ---
@app.get(
    "/api/v1/history",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Sorgu gecmisi",
    description="Son sorgulari listeler.",
)
async def api_history(limit: int = 20, clear: bool = False) -> GenericResponse:
    from query_history import QueryHistory

    hist = QueryHistory()
    if clear:
        hist.clear()
        return GenericResponse(success=True, message="Gecmis temizlendi")
    recent = hist.recent(limit=limit)
    return GenericResponse(success=True, data={"history": recent, "count": len(recent)})


# --- Profiles (GET) ---
@app.get(
    "/api/v1/profiles",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Profil yonetimi",
    description="Proje profillerini listeler.",
)
async def api_profiles(action: str = "list", name: str = "") -> GenericResponse:
    from profiles import ProfileManager

    pm = ProfileManager()
    if action == "list":
        profiles = pm.list()
        return GenericResponse(success=True, data={"profiles": profiles})
    elif action == "current":
        cur = pm.current
        meta = pm.get(cur) if cur else {}
        return GenericResponse(success=True, data={"active": cur, "meta": meta})
    return GenericResponse(
        success=False, message="Gecersiz action. Kullanim: ?action=list|current"
    )


# --- Dependency Graph (GET) ---
@app.get(
    "/api/v1/depgraph",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Bagimlilik grafigi",
    description="Proje modulleri arasi bagimlilik grafigi.",
)
async def api_depgraph() -> GenericResponse:
    try:
        from depgraph import DepGraph

        dg = DepGraph()
        if not dg.load():
            return GenericResponse(success=False, message="Metadata bulunamadi")
        most_imported = dg.most_imported(20)
        most_called = dg.most_called(20)
        return GenericResponse(
            success=True,
            data={
                "most_imported": most_imported,
                "most_called": most_called,
            },
        )
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- Advisor (GET) ---
@app.get(
    "/api/v1/advisor",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Gelistirme onerileri",
    description="Proaktif kod gelistirme onerileri.",
)
async def api_advisor() -> GenericResponse:
    try:
        from advisor import ProactiveAdvisor

        adv = ProactiveAdvisor()
        adv.load()
        advice = adv.briefing()
        return GenericResponse(success=True, data={"advice": str(advice)[:3000]})
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- Lint (GET) ---
@app.get(
    "/api/v1/lint",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Lint kontrolu",
    description="Flake8 ve Mypy lint sonuclarini dondurur.",
)
async def api_lint() -> GenericResponse:
    try:
        import os
        import subprocess
        import sys

        python = os.environ.get("CODE_RAG_PYTHON", sys.executable)
        root = str(__import__("pathlib").Path(__file__).resolve().parent)
        data = {}
        for tool in ["flake8", "mypy"]:
            try:
                r = subprocess.run(
                    [python, "-m", tool, root, "--count" if tool == "flake8" else ""],
                    capture_output=True,
                    text=True,
                    timeout=120,
                    cwd=root,
                )
                data[tool] = {
                    "exit_code": r.returncode,
                    "output": r.stdout[:2000],
                    "errors": r.stderr[:500],
                }
            except Exception as e:
                data[tool] = {"error": str(e)}
        return GenericResponse(success=True, data=data)
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- Rules (GET) ---
@app.get(
    "/api/v1/rules",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Kural zinciri",
    description="Aktif kural zincirini ve kural listesini dondurur.",
)
async def api_rules() -> GenericResponse:
    try:
        from rule_chain import RuleChainEngine

        rce = RuleChainEngine()
        rules = getattr(rce, "_rules", [])
        chain = [str(r) for r in rules] if rules else []
        return GenericResponse(
            success=True, data={"chain": chain, "rule_count": len(chain)}
        )
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- CFG (GET) ---
@app.get(
    "/api/v1/cfg/{func_name}",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="CFG analizi",
    description="Bir fonksiyonun kontrol akis grafigini (CFG) dondurur.",
)
async def api_cfg(func_name: str) -> GenericResponse:
    try:
        from cfg_analyzer import CFGAnalyzer

        cfg = CFGAnalyzer()
        result = cfg.analyze_function(func_name)
        return GenericResponse(
            success=True, data={"function": func_name, "cfg": str(result)[:3000]}
        )
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# --- QuickScan (POST) ---
@app.post(
    "/api/v1/quickscan",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Hizli tarama",
    description="Indexleme + analiz + rapor — hepsi bir arada.",
)
async def api_quickscan(path: str = "") -> GenericResponse:
    from config import get_config
    from rag_engine import RAGEngine

    cfg = get_config()
    target = path or str(cfg.project_root)
    engine = RAGEngine()
    try:
        result = engine.index(target)
        if "error" in result:
            return GenericResponse(success=False, message=result["error"])
        engine.load_index()
        from analyzer_context import AnalyzerContext

        ctx = AnalyzerContext()
        if ctx.load():
            findings = ctx.analyze_all(top_n=10)
            return GenericResponse(
                success=True,
                data={
                    "index": result,
                    "findings": findings,
                    "finding_count": len(findings),
                },
            )
    finally:
        engine.close()
    return GenericResponse(success=True, data={"message": "Tarama tamamlandi"})


# --- Backup (POST) ---
@app.post(
    "/api/v1/backup",
    response_model=GenericResponse,
    tags=["Analysis"],
    summary="Proje yedekleme",
    description="Proje dizinini .tar.gz olarak yedekler.",
)
async def api_backup() -> GenericResponse:
    try:
        import datetime
        import tarfile

        from config import get_config

        output_dir = get_config().project_root / "backup"
        output_dir.mkdir(exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = output_dir / f"code_rag_pro_{timestamp}.tar.gz"
        exclude = {
            "__pycache__",
            ".git",
            ".pytest_cache",
            ".venv",
            "venv",
            "node_modules",
            "dist",
            "build",
            ".cache",
        }
        with tarfile.open(backup_file, "w:gz") as tar:
            tar.add(
                str(get_config().project_root),
                arcname="code_rag_pro",
                filter=lambda ti: (
                    None if __import__("pathlib").Path(ti.name).name in exclude else ti
                ),
            )
        return GenericResponse(success=True, data={"backup_path": str(backup_file)})
    except Exception as e:
        return GenericResponse(success=False, message=str(e)[:200])


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    import uvicorn

    get_config()
    print("Code-RAG Pro API v8 — http://0.0.0.0:8001")
    print("Docs: http://localhost:8001/docs")
    uvicorn.run("server:app", host="0.0.0.0", port=8001, log_level="warning")


if __name__ == "__main__":
    main()
