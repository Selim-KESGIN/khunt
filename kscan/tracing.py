"""
Code-RAG Pro — OpenTelemetry Tracing.

Usage:
    from tracing import init_tracing, get_tracer, create_span

    # once at startup:
    init_tracing("code-rag-pro")

    # inside the endpoint:
    @app.get("/api/v1/search")
    async def search():
        with create_span("search.query"):
            results = engine.search(query)
            return results

Author: Selim Keskin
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
    """Start OpenTelemetry tracing.

    Args:
        service_name: service name (shown in traces).
        endpoint: OTLP exporter endpoint (None ise console exporter).
        sampling_rate: sampling ratio 0-1 (1.0 = all traces).

    Returns:
        bool: True on success.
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

        # exporter selection
        if endpoint:
            try:
                from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (  # type: ignore
                    OTLPSpanExporter,
                )

                otlp_exporter = OTLPSpanExporter(endpoint=endpoint, insecure=True)
                from opentelemetry.sdk.trace.export import BatchSpanProcessor

                provider.add_span_processor(BatchSpanProcessor(otlp_exporter))
                logger.info(f"OTLP exporter started: {endpoint}")
            except ImportError:
                logger.warning(
                    "opentelemetry-exporter-otlp is not installed: "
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
                logger.info("console exporter started (no endpoint given)")
            except ImportError:
                logger.warning("ConsoleSpanExporter not found")
                return False

        trace.set_tracer_provider(provider)
        _tracer_provider = provider
        _tracer = trace.get_tracer(service_name)
        _HAS_OTEL = True
        logger.info(f"OpenTelemetry tracing started: service={service_name}, sampling={sampling_rate}")
        return True

    except ImportError:
        logger.warning("OpenTelemetry is not installed: pip install opentelemetry-api opentelemetry-sdk")
        _HAS_OTEL = False
        return False


def get_tracer() -> Optional[Any]:
    """Return the active tracer (None when tracing is disabled)."""
    return _tracer


def is_available() -> bool:
    """Tracing active mi?"""
    return _HAS_OTEL


def create_span(name: str, attributes: Optional[dict] = None):
    """Create a trace span as a context manager.

    Usage:
        with create_span("search.query", {"query_length": len(query)}):
            results = engine.search(query)
    """
    if _tracer is None:
        return _no_op_span()
    return _tracer.start_as_current_span(name, attributes=attributes)


class _no_op_span:
    """Empty context manager when tracing is unavailable."""

    def __enter__(self) -> None:
        pass

    def __exit__(self, *args: Any, **kwargs: Any) -> None:
        pass


def set_attributes(span_name: str, **attributes: Any) -> None:
    """Active span'a attribute adds."""
    if _tracer is None:
        return
    from opentelemetry import trace

    current_span = trace.get_current_span()
    if current_span:
        for key, value in attributes.items():
            current_span.set_attribute(str(key), str(value))
