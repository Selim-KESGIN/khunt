"""
Code-RAG Pro — OpenTelemetry Tracing.

Kullanım:
    from tracing import init_tracing, get_tracer, create_span

    # Başlangıçta bir kez:
    init_tracing("code-rag-pro")

    # Endpoint içinde:
    @app.get("/api/v1/search")
    async def search():
        with create_span("search.query"):
            results = engine.search(query)
            return results
"""

import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

_HAS_OTEL: bool = False
_tracer: Optional[Any] = None
_tracer_provider: Optional[Any] = None


def init_tracing(
    service_name: str = "code-rag-pro",
    endpoint: Optional[str] = None,
    sampling_rate: float = 1.0,
) -> bool:
    """OpenTelemetry tracing başlatır.

    Args:
        service_name: Servis adı (trace'lerde görünür).
        endpoint: OTLP exporter endpoint (None ise console exporter).
        sampling_rate: 0-1 arası sampling oranı (1.0 = tüm trace'ler).

    Returns:
        bool: Başarılı ise True.
    """
    global _HAS_OTEL, _tracer, _tracer_provider

    try:
        from opentelemetry import trace
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.sampling import TraceIdRatioBased

        resource = Resource.create({"service.name": service_name})
        sampler = TraceIdRatioBased(sampling_rate)

        provider = TracerProvider(resource=resource, sampler=sampler)

        # Exporter seçimi
        if endpoint:
            try:
                from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (
                    OTLPSpanExporter,
                )  # type: ignore

                otlp_exporter = OTLPSpanExporter(endpoint=endpoint, insecure=True)
                from opentelemetry.sdk.trace.export import BatchSpanProcessor

                provider.add_span_processor(BatchSpanProcessor(otlp_exporter))
                logger.info(f"OTLP exporter başlatıldı: {endpoint}")
            except ImportError:
                logger.warning(
                    "opentelemetry-exporter-otlp kurulu değil: "
                    "pip install opentelemetry-exporter-otlp-proto-grpc"
                )
                return False
        else:
            try:
                from opentelemetry.sdk.trace.export import (
                    ConsoleSpanExporter,
                    SimpleSpanProcessor,
                )

                provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
                logger.info("Console exporter başlatıldı (endpoint belirtilmedi)")
            except ImportError:
                logger.warning("ConsoleSpanExporter bulunamadı")
                return False

        trace.set_tracer_provider(provider)
        _tracer_provider = provider
        _tracer = trace.get_tracer(service_name)
        _HAS_OTEL = True
        logger.info(
            f"OpenTelemetry tracing başlatıldı: service={service_name}, sampling={sampling_rate}"
        )
        return True

    except ImportError:
        logger.warning(
            "OpenTelemetry kurulu değil: pip install opentelemetry-api opentelemetry-sdk"
        )
        _HAS_OTEL = False
        return False


def get_tracer() -> Optional[Any]:
    """Aktif tracer'ı döner (None ise tracing devre dışı)."""
    return _tracer


def is_available() -> bool:
    """Tracing aktif mi?"""
    return _HAS_OTEL


def create_span(name: str, attributes: Optional[dict] = None):
    """Context manager ile trace span oluşturur.

    Kullanım:
        with create_span("search.query", {"query_length": len(query)}):
            results = engine.search(query)
    """
    if _tracer is None:
        return _no_op_span()
    return _tracer.start_as_current_span(name, attributes=attributes)


class _no_op_span:
    """Tracing yoksa boş context manager."""

    def __enter__(self) -> None:
        pass

    def __exit__(self, *args: Any, **kwargs: Any) -> None:
        pass


def set_attributes(span_name: str, **attributes: Any) -> None:
    """Aktif span'a attribute ekler."""
    if _tracer is None:
        return
    from opentelemetry import trace

    current_span = trace.get_current_span()
    if current_span:
        for key, value in attributes.items():
            current_span.set_attribute(str(key), str(value))
