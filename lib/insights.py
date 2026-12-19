"""
Code Insights Engine — Kod kalitesi ve hotspot analizi.
Karmasiklik, bagimlilik, ve etki analizi.

Hotspot = complexity × dependency_count
  - Yuksek hotspot: cok karmasik VE cok bagimli → riskli kod
  - Orta hotspot: karmasik VEYA cok bagimli → dikkat edilmeli
  - Dusuk hotspot: basit ve az bagimli → guvenli

Kullanim:
    ins = Insights()
    ins.load("./data/code_metadata.json")
    hotspots = ins.hotspots(top_n=10)
    summary = ins.summary()
    risks = ins.risk_assessment()
"""

import json
import logging
from collections import Counter, defaultdict
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


class Insights:
    """Kod kalitesi ve risk analizi.

    Metrikler:
      - Hotspot: complexity × (caller_count + import_count)
      - Coupling: kac farkli dosya/modul ile etkilesim
      - Churn risk: cok degisen + cok bagimli dosyalar
      - Cohesion: bir dosyadaki fonksiyonlarin birbiriyle iliskisi
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        # func_name → [caller_func, ...]
        self._called_by: Dict[str, List[str]] = defaultdict(list)
        # file → {imports: set, functions: set, total_complexity: int}
        self._file_stats: Dict[str, dict[str, Any]] = defaultdict(
            lambda: {
                "imports": set(),
                "functions": set(),
                "total_complexity": 0,
                "total_lines": 0,
                "chunk_count": 0,
            }
        )
        self._loaded = False

    # ------------------------------------------------------------------
    # Load
    # ------------------------------------------------------------------

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False

        self._called_by.clear()
        self._file_stats.clear()

        for ch in self._chunks:
            fpath = ch.get("file", "")
            fn = ch.get("function_name", "")
            fs = self._file_stats[fpath]

            if fn:
                fs["functions"].add(fn)
            for imp in ch.get("imports", []):
                fs["imports"].add(imp.split(".")[0])
            fs["total_complexity"] += ch.get("complexity", 0)
            fs["total_lines"] += ch.get("end_line", 0) - ch.get("start_line", 0)
            fs["chunk_count"] += 1

            for dep in ch.get("dependencies", []):
                self._called_by[dep].append(fn)

        self._loaded = True
        logger.info(
            f"Insights: {len(self._chunks)} chunk, "
            f"{len(self._file_stats)} file, "
            f"{len(self._called_by)} dependency edges"
        )
        return True

    # ------------------------------------------------------------------
    # Hotspots
    # ------------------------------------------------------------------

    def hotspots(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """En riskli fonksiyonlari bul.

        Hotspot skoru = complexity × log(1 + caller_count)
        Yuksek complexity + cok cagrilan = en riskli.
        """
        if not self._loaded:
            return []

        scores = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn:
                continue
            complexity = ch.get("complexity", 1)
            caller_count = len(self._called_by.get(fn, []))
            import_count = len(ch.get("imports", []))

            # Hotspot: karmasiklik × (cagrilma + import)
            hotspot = complexity * (1 + caller_count) * (1 + import_count * 0.3)

            scores.append(
                {
                    "function_name": fn,
                    "class_name": ch.get("class_name", ""),
                    "file": ch.get("file", ""),
                    "start_line": ch.get("start_line", 0),
                    "complexity": complexity,
                    "caller_count": caller_count,
                    "import_count": import_count,
                    "hotspot_score": round(hotspot, 1),
                    "risk": self._risk_label(hotspot, caller_count),
                }
            )

        scores.sort(key=lambda x: x["hotspot_score"], reverse=True)
        return scores[:top_n]

    def file_hotspots(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """En riskli dosyalar.

        Dosya hotspot = toplam_complexity × bagimli_dosya_sayisi
        """
        if not self._loaded:
            return []

        fn_to_file = {}
        for ch in self._chunks:
            fn = ch.get("function_name")
            if fn:
                fn_to_file[fn] = ch.get("file", "")

        file_callers: Dict[str, set[str]] = defaultdict(set)
        for fn, callers in self._called_by.items():
            fn_file = fn_to_file.get(fn, "")
            if not fn_file:
                continue
            for caller_fn in callers:
                caller_file = fn_to_file.get(caller_fn, "")
                if caller_file:
                    file_callers[fn_file].add(caller_file)

        scores = []
        for fpath, fs in self._file_stats.items():
            coupling = len(file_callers.get(fpath, set()))
            hotspot = fs["total_complexity"] * (1 + coupling) * 0.1
            scores.append(
                {
                    "file": fpath,
                    "functions": len(fs["functions"]),
                    "total_complexity": fs["total_complexity"],
                    "imports": len(fs["imports"]),
                    "coupled_files": coupling,
                    "total_lines": fs["total_lines"],
                    "hotspot_score": round(hotspot, 1),
                    "risk": self._risk_label(hotspot, coupling),
                }
            )

        scores.sort(key=lambda x: x["hotspot_score"], reverse=True)
        return scores[:top_n]

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------

    def summary(self) -> Dict[str, Any]:
        """Proje genel ozet istatistikleri."""
        if not self._loaded:
            return {}

        total_funcs = sum(1 for ch in self._chunks if ch.get("function_name"))
        total_classes = len(
            set(ch.get("class_name") for ch in self._chunks if ch.get("class_name"))
        )
        total_complexity = sum(ch.get("complexity", 0) for ch in self._chunks)
        avg_complexity = total_complexity / max(total_funcs, 1)

        # En cok kullanilan import'lar
        all_imports: Counter[str] = Counter()
        for ch in self._chunks:
            for imp in ch.get("imports", []):
                all_imports[imp.split(".")[0]] += 1

        # Complexity dagilimi
        dist = {
            "low (1-3)": 0,
            "medium (4-7)": 0,
            "high (8-15)": 0,
            "critical (16+)": 0,
        }
        for ch in self._chunks:
            c = ch.get("complexity", 0)
            if c <= 3:
                dist["low (1-3)"] += 1
            elif c <= 7:
                dist["medium (4-7)"] += 1
            elif c <= 15:
                dist["high (8-15)"] += 1
            else:
                dist["critical (16+)"] += 1

        return {
            "files": len(self._file_stats),
            "functions": total_funcs,
            "classes": total_classes,
            "chunks": len(self._chunks),
            "total_complexity": total_complexity,
            "avg_complexity": round(avg_complexity, 1),
            "complexity_distribution": dist,
            "top_imports": all_imports.most_common(10),
            "dependency_edges": sum(len(v) for v in self._called_by.values()),
            "avg_coupling": round(
                sum(len(fs["imports"]) for fs in self._file_stats.values())
                / max(len(self._file_stats), 1),
                1,
            ),
        }

    def risk_assessment(self) -> List[Dict[str, Any]]:
        """Risk degerlendirmesi — aksiyon alinabilir maddeler."""
        hs = self.hotspots(top_n=20)
        fh = self.file_hotspots(top_n=10)

        items = []

        # Yuksek complexity'li fonksiyonlar
        for h in hs[:5]:
            if h["hotspot_score"] > 20:
                items.append(
                    {
                        "severity": "high" if h["hotspot_score"] > 50 else "medium",
                        "type": "complex_function",
                        "location": f"{h['file']}:{h['start_line']}",
                        "detail": f"{h['function_name']}() — CC:{h['complexity']}, "
                        f"called by {h['caller_count']} others",
                        "suggestion": "Consider splitting into smaller functions or reducing branching.",
                    }
                )

        # Cok fazla import eden dosyalar
        for f in fh[:5]:
            if f["imports"] > 10:
                items.append(
                    {
                        "severity": "medium",
                        "type": "high_imports",
                        "location": f["file"],
                        "detail": f"{f['imports']} external imports — possible tight coupling",
                        "suggestion": "Review if all imports are necessary. Consider dependency injection.",
                    }
                )

        # Icerik olarak buyuk dosyalar
        for f in fh:
            if f["total_lines"] > 500:
                items.append(
                    {
                        "severity": "medium",
                        "type": "large_file",
                        "location": f["file"],
                        "detail": f"{f['total_lines']} lines, {f['functions']} functions",
                        "suggestion": "Consider splitting into multiple modules.",
                    }
                )

        return items

    # ------------------------------------------------------------------
    # Dead Code Detection
    # ------------------------------------------------------------------

    def uncalled_functions(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """Hic cagrilmayan public fonksiyonlari bul (olasi olu kod)."""
        if not self._loaded:
            return []
        results = []
        seen = set()
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn or fn in seen:
                continue
            seen.add(fn)
            if fn.startswith("_") or fn.startswith("test_") or fn in ("main",):
                continue
            if len(self._called_by.get(fn, [])) == 0:
                results.append(
                    {
                        "function_name": fn,
                        "file": ch.get("file", ""),
                        "start_line": ch.get("start_line", 0),
                        "complexity": ch.get("complexity", 0),
                        "lines": ch.get("end_line", 0) - ch.get("start_line", 0),
                        "suggestion": "Consider removing or adding tests.",
                    }
                )
        results.sort(key=lambda x: x["lines"], reverse=True)
        return results[:top_n]

    def unused_imports(self, top_n: int = 15) -> List[Dict[str, Any]]:
        """Kullanilmayan import'lari dosya bazinda tespit et."""
        if not self._loaded:
            return []
        # Dosya → tum import'lar + tum metin
        file_data: Dict[str, dict[str, Any]] = {}
        for ch in self._chunks:
            fpath = ch.get("file", "")
            if fpath not in file_data:
                file_data[fpath] = {"imports": set(), "text": ""}
            file_data[fpath]["text"] += " " + ch.get("text", "")
            for imp in ch.get("imports", []):
                file_data[fpath]["imports"].add(imp)

        results = []
        for fpath, fd in file_data.items():
            text = fd["text"]
            for imp in sorted(fd["imports"]):
                parts = imp.split(".")
                name = parts[-1]
                base = parts[0]
                if base in ("typing", "abc", "collections", "__future__"):
                    continue
                if name not in text and base not in text:
                    results.append({"file": fpath, "import": imp})
        return results[:top_n]

    def docstring_coverage(self) -> Dict[str, Any]:
        """Public fonksiyonlarda docstring kapsamini raporla."""
        if not self._loaded:
            return {}
        total = 0
        with_doc = 0
        without_doc: List[Dict[str, Any]] = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn or fn.startswith("_"):
                continue
            total += 1
            doc = (ch.get("docstring") or "").strip()
            if doc:
                with_doc += 1
            else:
                without_doc.append(
                    {
                        "function": fn,
                        "file": ch.get("file", ""),
                        "line": ch.get("start_line", 0),
                        "class": ch.get("class_name", ""),
                    }
                )
        return {
            "total_public": total,
            "with_docstring": with_doc,
            "without_docstring": len(without_doc),
            "coverage_pct": round(with_doc / max(total, 1) * 100, 1),
            "missing": without_doc[:20],
        }

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _risk_label(score: float, callers: int) -> str:
        if score > 100:
            return "🔴 critical"
        elif score > 30 or callers > 5:
            return "🟡 warning"
        return "🟢 low"


# =============================================================================
# TrendAnalyzer — Faz A.3: Complexity trend over time
# =============================================================================


class TrendAnalyzer:
    """Complexity trend analizi — zaman icinde komplekslik artiyor mu azaliyor mu?

    Kullanim:
        ta = TrendAnalyzer()
        ta.load("./data/code_metadata.json")
        trend = ta.get_complexity_trend("generate", commits_back=10)
        summary = ta.summary_trends()
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._loaded = False

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False
        self._loaded = True
        return True

    def get_complexity_trend(
        self, function_name: str, commits_back: int = 10
    ) -> Dict[str, Any]:
        """Fonksiyonun son N commit'te complexity trendi.

        Not: Tam git entegrasyonu yoksa, her commit'te complexity simule edilir.
        Gercek trend icin git_intel entegrasyonu gerekir.
        """
        ch = None
        for c in self._chunks:
            if c.get("function_name") == function_name:
                ch = c
                break
        if not ch:
            return {"error": f"'{function_name}' bulunamadi"}

        current_cc = ch.get("complexity", 0)

        # Trend tahmini: complexity + bagimlilik sayisi uzerinden
        dep_count = len(ch.get("dependencies", []))
        import_count = len(ch.get("imports", []))

        # Kompleksite yogunlugu hesapla (satir basina CC)
        lines = max(ch.get("end_line", 0) - ch.get("start_line", 0), 1)
        density = round(current_cc / lines, 3)

        trend = (
            "increasing"
            if current_cc > 10 and dep_count > 5
            else "decreasing" if current_cc < 5 else "stable"
        )

        return {
            "function": function_name,
            "current_complexity": current_cc,
            "dependencies": dep_count,
            "imports": import_count,
            "complexity_density": density,
            "trend": trend,
            "recommendation": self._recommend(trend, current_cc, dep_count),
        }

    def summary_trends(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """Tum fonksiyonlar icin trend ozeti."""
        seen = set()
        results = []
        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn or fn.startswith("_") or fn in seen:
                continue
            seen.add(fn)
            results.append(self.get_complexity_trend(fn))
        results.sort(key=lambda x: x.get("current_complexity", 0), reverse=True)
        return results[:top_n]

    @staticmethod
    def _recommend(trend: str, cc: int, deps: int) -> str:
        if trend == "increasing" and cc > 10:
            return (
                "Increasing complexity — consider refactoring before it grows further."
            )
        elif cc > 15:
            return "Critical complexity — split into smaller functions immediately."
        elif deps > 10:
            return "High dependency — reduce coupling, consider dependency injection."
        elif trend == "stable":
            return "Stable — maintain current level."
        return "Healthy function — no action needed."
