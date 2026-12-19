"""
Runtime Resource Behavior Analyzer — Yeni Modul.
Buyuk veri operasyonlarinda bellek sicramalari ve akumulatif sizintilari
calisma zamaninda yakalayan akilli denetci.

Mimari Kararlar:
  1. Context Manager (primary) + Decorator (syntactic sugar) — ikisi de var
  2. Feature Toggle: RESOURCE_ANALYZER_ENABLED=true olmadan sifir overhead
  3. Cikti: BugScanner uyumlu finding formati + JSON report + dashboard

Uc dedektor:
  1. Linear Accumulation Detector — her adimda RSS surekli artiyorsa leak var
  2. Peak Memory Spike Detector — anlik RAM sicramasi (batch boyutu kaynakli)
  3. OS Page Cache Tracker — Linux page cache sismesi (OOM riski)

Kullanim (Context Manager — onerilen):
    with ResourceAnalyzer(label=\"Phase1-Chunking\") as ra:
        process_huge_batch(data)
    findings = ra.findings  # BugScanner uyumlu

Kullanim (Decorator):
    @ResourceAnalyzer.monitor
    def process_huge_batch(data): ...

Kullanim (Feature Toggle — production'da sifir overhead):
    export RESOURCE_ANALYZER_ENABLED=true  # sadece test/benchmark'ta

Entegrasyon: Mevcut finding formati, domain plugin, dashboard API.
"""

import json
import logging
import os
import threading
import time
from dataclasses import dataclass
from functools import wraps
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

logger = logging.getLogger(__name__)

# Feature Toggle: sadece TEST/benchmark ortaminda aktif
_FEATURE_ENABLED = os.getenv("RESOURCE_ANALYZER_ENABLED", "").lower() in (
    "true",
    "1",
    "yes",
    "on",
)

try:
    import psutil

    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False
    if _FEATURE_ENABLED:
        logger.warning("psutil paketi kurulu degil. pip install psutil")

# Dashboard/JSON report path
REPORT_PATH = Path("./data/resource_reports")


@dataclass
class ResourceSnapshot:
    """Tek bir zaman noktasindaki kaynak durumu."""

    timestamp: float
    rss_mb: float  # Python surec RSS (MB)
    vms_mb: float  # Virtual memory (MB)
    cpu_percent: float  # Surec CPU %
    os_cached_mb: float  # Linux page cache (MB)
    os_available_mb: float  # Kullanilabilir RAM (MB)
    step_name: str = ""


class ResourceAnalyzer:
    """Calisma zamani kaynak davranisi analizoru.

    Context manager, decorator ve manuel modda calisabilir.
    Tum finding'ler standart formatta (rule_id, severity, message, fix).

    Feature Toggle: RESOURCE_ANALYZER_ENABLED=true degilse sifir overhead.
    Production'da enable edilmezse hicbir olcum yapilmaz.
    """

    THRESHOLDS: Dict[str, float] = {
        "linear_leak_mb": 50.0,
        "peak_spike_ratio": 3.0,
        "cache_growth_mb": 100.0,
        "cpu_saturation": 90.0,
    }

    def __init__(
        self,
        check_interval_sec: float = 0.5,
        thresholds: Optional[Dict[str, float]] = None,
        auto_start: bool = False,
        label: str = "",
        save_report: bool = False,
    ) -> None:
        self.label = label
        self.interval = check_interval_sec
        self.thresholds = thresholds or self.THRESHOLDS
        self._save_report = save_report
        self._snapshots: List[ResourceSnapshot] = []
        self._findings: List[Dict[str, Any]] = []
        self._monitoring = False
        self._monitor_thread: Optional[threading.Thread] = None
        self._lock = threading.Lock()
        self._peak_rss: float = 0.0
        self._peak_cache: float = 0.0

        # Feature toggle: enabled degilse sifir overhead
        self._enabled = _FEATURE_ENABLED
        if not self._enabled:
            logger.debug(
                "ResourceAnalyzer devre disi. "
                "Aktif etmek icin: export RESOURCE_ANALYZER_ENABLED=true"
            )
            return

        if not HAS_PSUTIL:
            logger.warning("psutil yuklu degil — ResourceAnalyzer pasif")
            self._enabled = False
            return

        self._process = psutil.Process()

        if auto_start and self._enabled:
            self.start()

    # ------------------------------------------------------------------
    # Context Manager Protocol
    # ------------------------------------------------------------------

    def __enter__(self) -> "ResourceAnalyzer":
        self.start()
        return self

    def __exit__(self, *args: Any) -> None:
        if not self._enabled:
            return
        self.stop()
        self._evaluate()

        # Dashboard entegrasyonu: JSON raporu diske yaz
        if self._save_report or os.getenv("RESOURCE_ANALYZER_SAVE", "").lower() in (
            "true",
            "1",
        ):
            self.save_report()

    # ------------------------------------------------------------------
    # Decorator Protocol
    # ------------------------------------------------------------------

    @classmethod
    def monitor(cls, func: Callable[..., Any]) -> Callable[..., Any]:
        """Dekorator: fonksiyonu ResourceAnalyzer ile sarar.

        Finding'leri func._resource_findings alanina yazar.
        """

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            with cls() as ra:
                result = func(*args, **kwargs)
            wrapper._resource_findings = ra.findings  # type: ignore[attr-defined]
            wrapper._resource_report = ra.report()  # type: ignore[attr-defined]
            return result

        wrapper._resource_findings = []  # type: ignore[attr-defined]
        wrapper._resource_report = {}  # type: ignore[attr-defined]
        return wrapper

    # ------------------------------------------------------------------
    # Monitoring Control
    # ------------------------------------------------------------------

    def start(self) -> None:
        """Arka plan izleme thread'ini baslat."""
        if not self._enabled or self._monitoring:
            return
        self._monitoring = True
        self._snapshots.clear()
        self._findings.clear()
        self._peak_rss = 0.0
        self._peak_cache = 0.0
        self._monitor_thread = threading.Thread(target=self._monitor_loop)
        self._monitor_thread.daemon = True
        self._monitor_thread.start()
        self._take_snapshot("start")

    def stop(self) -> None:
        """Izlemeyi durdur."""
        self._monitoring = False
        if self._monitor_thread:
            self._monitor_thread.join(timeout=2.0)
        self._take_snapshot("stop")

    def step(self, step_name: str = "") -> None:
        """Manuel ornekleme adimi (batch donguleri icin)."""
        self._take_snapshot(step_name)

    # ------------------------------------------------------------------
    # Internal Monitoring
    # ------------------------------------------------------------------

    def _monitor_loop(self) -> None:
        """Arka plan thread: periyodik olcum."""
        while self._monitoring:
            self._take_snapshot("background")
            time.sleep(self.interval)

    def _take_snapshot(self, step_name: str = "") -> None:
        """Anlik sistem durumunu kaydet."""
        try:
            mem = self._process.memory_info()
            cpu = self._process.cpu_percent(interval=0.05)
            vmem = psutil.virtual_memory()

            rss_mb = mem.rss / (1024**2)
            vms_mb = mem.vms / (1024**2)
            cached_mb = getattr(vmem, "cached", 0) / (1024**2)
            available_mb = vmem.available / (1024**2)

            snap = ResourceSnapshot(
                timestamp=time.time(),
                rss_mb=round(rss_mb, 1),
                vms_mb=round(vms_mb, 1),
                cpu_percent=round(cpu, 1),
                os_cached_mb=round(cached_mb, 1),
                os_available_mb=round(available_mb, 1),
                step_name=step_name,
            )

            with self._lock:
                self._snapshots.append(snap)
                if snap.rss_mb > self._peak_rss:
                    self._peak_rss = snap.rss_mb
                if snap.os_cached_mb > self._peak_cache:
                    self._peak_cache = snap.os_cached_mb

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            self._monitoring = False

    # ------------------------------------------------------------------
    # 3 Detectors
    # ------------------------------------------------------------------

    def _evaluate(self) -> None:
        """Tum dedektorleri calistir, finding'leri topla."""
        if len(self._snapshots) < 2:
            return

        self._findings.clear()
        self._detect_linear_leak()
        self._detect_peak_spike()
        self._detect_cache_growth()
        self._detect_cpu_saturation()

    def _detect_linear_leak(self) -> None:
        """Dedektor 1: Dogrusal bellek sizintisi.

        Ilk ve son RSS arasindaki fark > esik → akumulatif leak.
        """
        first_rss = self._snapshots[0].rss_mb
        last_rss = self._snapshots[-1].rss_mb
        delta = last_rss - first_rss
        threshold = self.thresholds["linear_leak_mb"]

        if delta > threshold:
            # Trend kontrolu: surekli artis mi?
            increasing_steps = 0
            for i in range(1, len(self._snapshots)):
                if self._snapshots[i].rss_mb > self._snapshots[i - 1].rss_mb:
                    increasing_steps += 1

            consistency = increasing_steps / max(len(self._snapshots) - 1, 1)

            if consistency > 0.7:  # %70'ten fazla adimda artis
                self._findings.append(
                    {
                        "rule_id": "RESOURCE-LINEAR-LEAK",
                        "severity": "error",
                        "message": (
                            f"Dogrusal bellek sizintisi tespit edildi: "
                            f"{first_rss:.0f} MB → {last_rss:.0f} MB "
                            f"(+{delta:.0f} MB, %{consistency*100:.0f} adimda artis)"
                        ),
                        "fix": (
                            "Worker-level isolation kullanin: "
                            "multiprocessing.Pool(maxtasksperchild=1) veya "
                            "her batch sonunda subprocess ile temiz bellek alani"
                        ),
                        "cwe": "CWE-404",
                        "location": "runtime",
                        "metrics": {
                            "start_rss_mb": round(first_rss, 1),
                            "end_rss_mb": round(last_rss, 1),
                            "delta_mb": round(delta, 1),
                            "consistency": round(consistency, 2),
                        },
                    }
                )

    def _detect_peak_spike(self) -> None:
        """Dedektor 2: Tepe bellek sicramasi.

        Peak RSS'in toplam RAM'e orani > esik → spike alarmi.
        """
        total_ram_mb = psutil.virtual_memory().total / (1024**2)
        peak_ratio = self._peak_rss / total_ram_mb
        threshold = self.thresholds["peak_spike_ratio"]

        if peak_ratio > threshold:
            # Sicrama ani mi (kisa sureli yukselis)?
            _peak_idx = max(
                range(len(self._snapshots)), key=lambda i: self._snapshots[i].rss_mb
            )  # noqa: F841
            duration = self._snapshots[-1].timestamp - self._snapshots[0].timestamp

            self._findings.append(
                {
                    "rule_id": "RESOURCE-PEAK-SPIKE",
                    "severity": "warning",
                    "message": (
                        f"Tepe bellek sicramasi: {self._peak_rss:.0f} MB "
                        f"(sistem RAM'inin %{peak_ratio*100:.0f}'i) "
                        f"— islem suresi: {duration:.1f}s"
                    ),
                    "fix": (
                        "Batch boyutunu kucultun. Ornegin 5000 → 2000 dokuman. "
                        "Generator/yield kullanarak bellek basincini dagitin."
                    ),
                    "cwe": "CWE-400",
                    "location": "runtime",
                    "metrics": {
                        "peak_rss_mb": round(self._peak_rss, 1),
                        "peak_ratio": round(peak_ratio, 2),
                        "total_ram_mb": round(total_ram_mb, 0),
                        "duration_sec": round(duration, 1),
                    },
                }
            )

    def _detect_cache_growth(self) -> None:
        """Dedektor 3: OS Page Cache takibi.

        Islem sirasinda page cache'teki artis > esik → OOM riski.
        """
        if not self._snapshots:
            return

        first_cache = self._snapshots[0].os_cached_mb
        last_cache = self._snapshots[-1].os_cached_mb
        delta = last_cache - first_cache
        threshold = self.thresholds["cache_growth_mb"]

        if delta > threshold:
            available = self._snapshots[-1].os_available_mb
            total = psutil.virtual_memory().total / (1024**2)

            self._findings.append(
                {
                    "rule_id": "RESOURCE-CACHE-GROWTH",
                    "severity": "warning",
                    "message": (
                        f"Linux Page Cache tehlikeli seviyede buyuyor: "
                        f"+{delta:.0f} MB ({first_cache:.0f} → {last_cache:.0f} MB). "
                        f"Kullanilabilir RAM: {available:.0f} / {total:.0f} MB"
                    ),
                    "fix": (
                        "Her batch sonunda sync && echo 1 > /proc/sys/vm/drop_caches. "
                        "Veya yazma buffer'ini Bash seviyesinde sarmalayarak "
                        "OS'in disk onbellegini manuel temizleyin."
                    ),
                    "cwe": "CWE-400",
                    "location": "runtime",
                    "metrics": {
                        "cache_start_mb": round(first_cache, 1),
                        "cache_end_mb": round(last_cache, 1),
                        "cache_delta_mb": round(delta, 1),
                        "available_ram_mb": round(available, 0),
                    },
                }
            )

    def _detect_cpu_saturation(self) -> None:
        """CPU doygunlugu tespiti (bonus)."""
        if not self._snapshots:
            return

        avg_cpu = sum(s.cpu_percent for s in self._snapshots) / len(self._snapshots)
        threshold = self.thresholds.get("cpu_saturation", 90.0)

        if avg_cpu > threshold:
            self._findings.append(
                {
                    "rule_id": "RESOURCE-CPU-SATURATION",
                    "severity": "info",
                    "message": (
                        f"CPU doygunlugu: ortalama %{avg_cpu:.0f} "
                        f"({len(self._snapshots)} ornekleme)"
                    ),
                    "fix": (
                        "Paralel islemeyi gozden gecirin. "
                        "threading yerine multiprocessing, "
                        "veya islemleri daha kucuk parcalara bolun."
                    ),
                    "cwe": "",
                    "location": "runtime",
                    "metrics": {
                        "avg_cpu_percent": round(avg_cpu, 1),
                        "peak_cpu_percent": round(
                            max(s.cpu_percent for s in self._snapshots), 1
                        ),
                    },
                }
            )

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @property
    def findings(self) -> List[Dict[str, Any]]:
        """Tum bulgular (BugScanner uyumlu formatta)."""
        return list(self._findings)

    def report(self) -> Dict[str, Any]:
        """Kapsamli kaynak raporu."""
        if not self._snapshots:
            return {"error": "No data collected"}

        rss_values = [s.rss_mb for s in self._snapshots]
        return {
            "duration_sec": round(
                self._snapshots[-1].timestamp - self._snapshots[0].timestamp, 2
            ),
            "sample_count": len(self._snapshots),
            "rss": {
                "start_mb": rss_values[0],
                "end_mb": rss_values[-1],
                "peak_mb": round(self._peak_rss, 1),
                "avg_mb": round(sum(rss_values) / len(rss_values), 1),
                "delta_mb": round(rss_values[-1] - rss_values[0], 1),
            },
            "os_cache": {
                "start_mb": self._snapshots[0].os_cached_mb,
                "end_mb": self._snapshots[-1].os_cached_mb,
                "peak_mb": round(self._peak_cache, 1),
            },
            "cpu_avg_percent": round(
                sum(s.cpu_percent for s in self._snapshots) / len(self._snapshots), 1
            ),
            "findings_count": len(self._findings),
            "findings": self._findings,
        }

    def summary(self) -> str:
        """Insan okunabilir ozet."""
        if not self._snapshots:
            return "Veri toplanamadi."

        r = self.report()
        lines = [
            "═══════════════════════════════════",
            "  Resource Behavior Analyzer",
            "═══════════════════════════════════",
            f"  Sure: {r['duration_sec']:.1f}s | Ornek: {r['sample_count']}",
            f"  RSS: {r['rss']['start_mb']:.0f} → {r['rss']['end_mb']:.0f} MB "
            f"(Peak: {r['rss']['peak_mb']:.0f} MB, Δ: {r['rss']['delta_mb']:+.0f} MB)",
            f"  OS Cache: {r['os_cache']['start_mb']:.0f} → {r['os_cache']['end_mb']:.0f} MB",
            f"  CPU: Ort. %{r['cpu_avg_percent']:.1f}",
            f"  Bulgu: {r['findings_count']} adet",
        ]

        for f_item in self._findings:
            icon = (
                "🔴"
                if f_item["severity"] == "error"
                else "🟡" if f_item["severity"] == "warning" else "ℹ️"
            )
            lines.append(f"  {icon} [{f_item['rule_id']}] {f_item['message'][:100]}")

        return "\n".join(lines)

    def save_report(self, path: Optional[str] = None) -> str:
        """JSON raporu diske kaydet (Grafana/dashboard entegrasyonu)."""
        report_path = Path(path) if path else REPORT_PATH
        report_path.mkdir(parents=True, exist_ok=True)

        from datetime import datetime

        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        label_slug = f"_{self.label}" if self.label else ""
        filename = report_path / f"resource_report{label_slug}_{ts}.json"

        report = self.report()
        report["label"] = self.label
        report["timestamp"] = datetime.now().isoformat()
        report["analyzer_version"] = "1.0"

        filename.write_text(json.dumps(report, indent=2, ensure_ascii=False))
        logger.info(f"Resource report saved: {filename}")
        return str(filename)
