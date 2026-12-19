"""
Performance Optimizer — Faz 19.
Paralel isleme, sonuc cache'leme, lazy loading, profiling.

Optimizasyonlar:
  - ResultCache: Analiz sonuclarini TTL ile cache'ler
  - ParallelRunner: Bagimsiz analizorleri paralel calistirir
  - LazyImports: Agir modulleri ihtiyac aninda yukler
  - PerfProfiler: Fonksiyon bazinda sure olcumu

Kullanim:
    cache = ResultCache(ttl_seconds=300)
    with Profiler(\"indexing\"):
        engine.index(path)
    runner = ParallelRunner()
    results = runner.run_all(func_name)
"""

import logging
import time
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Result Cache
# ---------------------------------------------------------------------------


class ResultCache:
    """TTL tabanli analiz sonuc cache'i.

    Ayni fonksiyonun tekrar analizini onler.
    Bellek kullanimi: max_size ile sinirli (LRU eviction).
    """

    def __init__(self, ttl_seconds: int = 300, max_size: int = 500) -> None:
        self._ttl = ttl_seconds
        self._max = max_size
        self._cache: OrderedDict[str, tuple[float, Any]] = OrderedDict()

    def _key(self, analyzer: str, func_name: str) -> str:
        return f"{analyzer}:{func_name}"

    def get(self, analyzer: str, func_name: str) -> Optional[Any]:
        key = self._key(analyzer, func_name)
        if key in self._cache:
            ts, result = self._cache[key]
            if time.time() - ts < self._ttl:
                self._cache.move_to_end(key)
                return result
            del self._cache[key]
        return None

    def set(self, analyzer: str, func_name: str, result: Any) -> None:
        key = self._key(analyzer, func_name)
        self._cache[key] = (time.time(), result)
        self._cache.move_to_end(key)
        if len(self._cache) > self._max:
            self._cache.popitem(last=False)

    def invalidate(self, analyzer: str = "", func_name: str = "") -> None:
        if not analyzer and not func_name:
            self._cache.clear()
        else:
            prefix = f"{analyzer}:" if analyzer else ""
            suffix = f":{func_name}" if func_name else ""
            to_remove = [
                k
                for k in self._cache
                if (not prefix or k.startswith(prefix))
                and (not suffix or k.endswith(suffix))
            ]
            for k in to_remove:
                del self._cache[k]

    def stats(self) -> Dict[str, Any]:
        return {
            "size": len(self._cache),
            "max_size": self._max,
            "ttl_seconds": self._ttl,
        }


# Singleton cache
_cache: Optional[ResultCache] = None


def get_cache() -> ResultCache:
    global _cache
    if _cache is None:
        _cache = ResultCache()
    return _cache


# ---------------------------------------------------------------------------
# Parallel Runner
# ---------------------------------------------------------------------------


class ParallelRunner:
    """Bagimsiz analizorleri thread pool ile paralel calistirir.

    Islem sirasi:
      1. Bagimsiz analizorler (bug scan, review, patterns) → paralel
      2. Bagimli analizorler (predict, risk) → sirali (onceki sonuclari kullanir)
    """

    def __init__(self, max_workers: int = 4) -> None:
        self._max_workers = max_workers
        self._cache = get_cache()

    def run_all(self, func_name: str) -> Dict[str, Any]:
        """Tum bagimsiz analizorleri paralel calistir."""
        tasks = {
            "bug_scan": lambda: self._run_bug_scan(func_name),
            "review": lambda: self._run_review(func_name),
            "patterns": lambda: self._run_patterns(func_name),
        }

        results = {}
        with ThreadPoolExecutor(max_workers=self._max_workers) as executor:
            futures = {executor.submit(task): name for name, task in tasks.items()}
            for future in as_completed(futures):
                name = futures[future]
                try:
                    results[name] = future.result()
                except Exception as e:
                    logger.debug(f"Parallel task {name} failed: {e}")
                    results[name] = {"error": str(e)[:100]}

        # Bagimli analizorler (sirali)
        if "bug_scan" in results:
            results["risk"] = self._run_risk(func_name, results["bug_scan"])

        return results

    def _run_bug_scan(self, func_name: str) -> Any:
        cached = self._cache.get("bug_scan", func_name)
        if cached:
            return cached
        from bug_scanner import BugScanner

        bs = BugScanner()
        bs.load()
        result = bs.scan_function(func_name)
        self._cache.set("bug_scan", func_name, result)
        return result

    def _run_review(self, func_name: str) -> Dict[str, Any]:
        cached = self._cache.get("review", func_name)
        if cached:
            return cached  # type: ignore[no-any-return]
        from reviewer import CodeReviewer

        rev = CodeReviewer()
        rev.load()
        result = rev.review_function(func_name)
        self._cache.set("review", func_name, result)
        return result

    def _run_patterns(self, func_name: str) -> Any:
        from patterns import PatternDetector

        pd = PatternDetector()
        pd.load()
        return pd.detect()

    def _run_risk(self, func_name: str, bug_result: Dict[str, Any]) -> Dict[str, Any]:
        from predictor import RiskPredictor

        rp = RiskPredictor()
        rp.load()
        return rp.predict_function(func_name)


# ---------------------------------------------------------------------------
# Lazy Import Helper
# ---------------------------------------------------------------------------


class LazyLoader:
    """Agir modulleri ihtiyac aninda yukleyen proxy.

    Ornek:
        np = LazyLoader("numpy")
        arr = np.array([1,2,3])  # numpy ilk kullanimda yuklenir
    """

    def __init__(self, module_name: str) -> None:
        self._module_name = module_name
        self._module: Optional[Any] = None

    def __getattr__(self, name: str) -> Any:
        if self._module is None:
            import importlib

            self._module = importlib.import_module(self._module_name)
        return getattr(self._module, name)


# ---------------------------------------------------------------------------
# Performance Profiler
# ---------------------------------------------------------------------------


@dataclass
class ProfileEntry:
    name: str
    elapsed_ms: float
    calls: int = 1


class Profiler:
    """Basit fonksiyon profiler'i.

    Kullanim:
        profiler = Profiler()
        with profiler.measure("indexing"):
            engine.index(path)
        profiler.report()
    """

    def __init__(self) -> None:
        self._entries: Dict[str, ProfileEntry] = {}
        self._stack: List[tuple[str, float]] = []

    def measure(self, name: str) -> "_ProfileContext":
        return _ProfileContext(self, name)

    def _start(self, name: str) -> None:
        self._stack.append((name, time.time()))

    def _stop(self) -> None:
        if not self._stack:
            return
        name, start = self._stack.pop()
        elapsed = (time.time() - start) * 1000
        if name in self._entries:
            self._entries[name].elapsed_ms += elapsed
            self._entries[name].calls += 1
        else:
            self._entries[name] = ProfileEntry(name=name, elapsed_ms=elapsed)

    def report(self) -> List[Dict[str, Any]]:
        entries = sorted(self._entries.values(), key=lambda e: -e.elapsed_ms)
        return [
            {
                "name": e.name,
                "total_ms": round(e.elapsed_ms, 1),
                "calls": e.calls,
                "avg_ms": round(e.elapsed_ms / e.calls, 1),
            }
            for e in entries
        ]

    def total_ms(self) -> float:
        return sum(e.elapsed_ms for e in self._entries.values())


class _ProfileContext:
    def __init__(self, profiler: Profiler, name: str):
        self._profiler = profiler
        self._name = name

    def __enter__(self) -> "_ProfileContext":
        self._profiler._start(self._name)
        return self

    def __exit__(self, *args: Any) -> None:
        self._profiler._stop()


# ---------------------------------------------------------------------------
# Hardware Profile
# ---------------------------------------------------------------------------


def detect_hardware() -> Dict[str, Any]:
    """Mevcut donanimi tespit et ve optimal ayarlari oner."""
    info: Dict[str, Any] = {"cpu_cores": 0, "gpu_available": False, "gpu_name": ""}

    # CPU
    try:
        import os

        info["cpu_cores"] = os.cpu_count() or 4
    except Exception:
        logger.debug("CPU core detection failed — defaulting to 4")
        info["cpu_cores"] = 4

    # GPU
    try:
        import subprocess

        result = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.total",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode == 0:
            info["gpu_available"] = True
            info["gpu_name"] = result.stdout.strip()
    except Exception:
        logger.debug("GPU detection failed — assuming CPU-only")

    # Recommendations
    if info["gpu_available"]:
        info["recommended_index_type"] = "IVF"
        info["recommended_batch_size"] = 64
        info["recommended_workers"] = min(info["cpu_cores"], 8)
    else:
        info["recommended_index_type"] = "Flat"
        info["recommended_batch_size"] = 16
        info["recommended_workers"] = max(info["cpu_cores"] - 1, 1)

    return info
