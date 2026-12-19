"""
Code-RAG Pro — Prometheus Metrics.

Basit, bagimlilik gerektirmeyen metrik toplama ve /metrics endpoint'i.

Metrikler:
  - code_rag_requests_total       (counter) — Toplam istek
  - code_rag_errors_total         (counter) — Hata sayisi
  - code_rag_request_duration_seconds (histogram) — Yanit sureleri
  - code_rag_index_size            (gauge) — Index boyutu
  - code_rag_cache_hit_rate        (gauge) — Cache hit oran
"""

import logging
import time
from collections import defaultdict
from typing import Any, Dict

logger = logging.getLogger(__name__)


class Metrics:
    """Basit metrik toplama — Prometheus uyumlu format."""

    def __init__(self) -> None:
        self._request_count: int = 0
        self._error_count: int = 0
        self._duration_buckets: Dict[float, int] = defaultdict(int)
        self._duration_sum: float = 0.0
        self._start_time: float = time.time()
        self._index_size: int = 0
        self._cache_hit_rate: float = 0.0
        self._endpoint_counts: Dict[str, int] = defaultdict(int)

    def record_request(self, endpoint: str = "unknown") -> None:
        self._request_count += 1
        self._endpoint_counts[endpoint] += 1

    def record_error(self) -> None:
        self._error_count += 1

    def record_duration(self, duration: float) -> None:
        self._duration_sum += duration
        # Histogram buckets: 0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0, +Inf
        buckets = [0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0]
        for b in buckets:
            if duration <= b:
                self._duration_buckets[b] += 1
                break
        else:
            self._duration_buckets[float("inf")] += 1

    def set_index_size(self, size: int) -> None:
        self._index_size = size

    def set_cache_hit_rate(self, rate: float) -> None:
        self._cache_hit_rate = rate

    def get_text(self) -> str:
        """Prometheus uyumlu text formatinda metrikler."""
        lines = []
        uptime = time.time() - self._start_time

        # HELP ve TYPE aciklamalari
        lines.append("# HELP code_rag_uptime_seconds Server uptime in seconds.")
        lines.append("# TYPE code_rag_uptime_seconds gauge")
        lines.append(f"code_rag_uptime_seconds {uptime:.2f}")

        lines.append("# HELP code_rag_requests_total Total number of HTTP requests.")
        lines.append("# TYPE code_rag_requests_total counter")
        lines.append(f"code_rag_requests_total {self._request_count}")

        # Endpoint bazinda sayim
        for endpoint, count in self._endpoint_counts.items():
            safe_endpoint = endpoint.replace("/", "_").replace("{", "").replace("}", "")
            lines.append(
                f'code_rag_requests_total{{endpoint="{safe_endpoint}"}} {count}'
            )

        lines.append("# HELP code_rag_errors_total Total number of HTTP errors.")
        lines.append("# TYPE code_rag_errors_total counter")
        lines.append(f"code_rag_errors_total {self._error_count}")

        lines.append(
            "# HELP code_rag_request_duration_seconds HTTP request duration in seconds."
        )
        lines.append("# TYPE code_rag_request_duration_seconds histogram")
        # Buckets
        bucket_strs = []
        buckets = [0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0, float("inf")]
        cumulative = 0
        for b in buckets:
            cumulative += self._duration_buckets[b]
            b_str = "+Inf" if b == float("inf") else f"{b:.2f}"
            bucket_strs.append(
                f'code_rag_request_duration_seconds_bucket{{le="{b_str}"}} {cumulative}'
            )
        lines.extend(bucket_strs)
        lines.append(f"code_rag_request_duration_seconds_sum {self._duration_sum:.6f}")
        lines.append(
            f"code_rag_request_duration_seconds_count {sum(self._duration_buckets.values())}"
        )

        lines.append(
            "# HELP code_rag_index_size Current index size (number of chunks)."
        )
        lines.append("# TYPE code_rag_index_size gauge")
        lines.append(f"code_rag_index_size {self._index_size}")

        lines.append("# HELP code_rag_cache_hit_rate Cache hit rate percentage.")
        lines.append("# TYPE code_rag_cache_hit_rate gauge")
        lines.append(f"code_rag_cache_hit_rate {self._cache_hit_rate:.1f}")

        return "\n".join(lines)

    def get_json(self) -> Dict[str, Any]:
        """JSON formatinda metrikler (dashboard icin)."""
        return {
            "uptime_seconds": round(time.time() - self._start_time, 2),
            "total_requests": self._request_count,
            "total_errors": self._error_count,
            "error_rate": round(
                self._error_count / max(self._request_count, 1) * 100, 1
            ),
            "index_size": self._index_size,
            "cache_hit_rate": round(self._cache_hit_rate, 1),
            "avg_duration_seconds": round(
                self._duration_sum / max(sum(self._duration_buckets.values()), 1), 4
            ),
            "total_durations_recorded": sum(self._duration_buckets.values()),
        }


# Global metrik nesnesi
_metrics = Metrics()


def get_metrics() -> Metrics:
    """Global metrik nesnesini al."""
    return _metrics
