"""
Change Impact Analyzer — "X'i degistirirsem ne kirilir?"
Cagri grafi kullanarak degisikligin etki alanini (blast radius) hesaplar.

Analizler:
  - downstream: X'in cagirdigi tum fonksiyonlar (etkilenebilir)
  - upstream:   X'i cagiran tum fonksiyonlar (bozulabilir)
  - blast_radius: upstream genisligi (kac fonksiyon etkilenir)
  - risk_score:   complexity × blast_radius (ne kadar riskli bir degisiklik)
  - affected_tests: etkilenebilecek test dosyalari (test_*.py pattern)

Kullanim:
    ia = ImpactAnalyzer()
    ia.load("./data/code_metadata.json")
    report = ia.analyze("generate")
    # → "generate degisirse 5 upstream, 3 downstream, risk: MEDIUM"
"""

import json
import logging
from collections import defaultdict, deque
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

logger = logging.getLogger(__name__)


class ImpactAnalyzer:
    """Degisiklik etki analizi motoru.

    Graf tabanli analiz:
      - Downstream: degisen fonksiyonun cagirdiklari
      - Upstream:   degisen fonksiyonu cagiranlar (asil risk burada)
      - Blast radius: tum upstream + onlarin upstream'i (recursive)
      - Risk skoru: complexity × blast_radius
    """

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        # func_name → [called_funcs]
        self._calls: Dict[str, Set[str]] = defaultdict(set)
        # func_name → [caller_funcs] (reverse graph)
        self._called_by: Dict[str, Set[str]] = defaultdict(set)
        # func_name → {complexity, file, line}
        self._func_info: Dict[str, Dict[str, Any]] = {}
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

        self._calls.clear()
        self._called_by.clear()
        self._func_info.clear()

        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn:
                continue
            self._func_info[fn] = {
                "complexity": ch.get("complexity", 1),
                "file": ch.get("file", ""),
                "start_line": ch.get("start_line", 0),
                "class_name": ch.get("class_name", ""),
            }
            for dep in ch.get("dependencies", []):
                self._calls[fn].add(dep)
                self._called_by[dep].add(fn)

        self._loaded = True
        logger.info(
            f"Impact: {len(self._calls)} func, " f"{len(self._called_by)} reverse edges"
        )
        return True

    # ------------------------------------------------------------------
    # Analysis
    # ------------------------------------------------------------------

    def analyze(self, func_name: str) -> Dict[str, Any]:
        """Bir fonksiyondaki degisikligin etkisini analiz et.

        Returns:
            {function, file, downstream, upstream, blast_radius,
             risk_score, risk_level, affected_files}
        """
        if not self._loaded:
            return {"error": "Metadata yuklu degil"}

        if func_name not in self._func_info:
            # partial match dene
            matches = [fn for fn in self._func_info if func_name in fn]
            if not matches:
                return {
                    "error": f"'{func_name}' bulunamadi. Benzer: {', '.join(matches[:5])}"
                }
            func_name = matches[0]

        info = self._func_info[func_name]

        # Downstream: bu fonksiyonun dogrudan cagirdiklari
        downstream = sorted(self._calls.get(func_name, set()))

        # Upstream: bu fonksiyonu dogrudan cagiranlar
        upstream = sorted(self._called_by.get(func_name, set()))

        # Blast radius: recursive upstream (BFS)
        blast = self._bfs_upstream(func_name)
        blast.remove(func_name)
        blast_list = sorted(blast)

        # Risk skoru
        cc = info["complexity"]
        risk = cc * len(blast_list)

        # Risk seviyesi
        if risk > 100 or len(blast_list) > 15:
            level = "🔴 CRITICAL"
        elif risk > 30 or len(blast_list) > 5:
            level = "🟡 MEDIUM"
        else:
            level = "🟢 LOW"

        # Etkilenecek dosyalar
        affected_files: Dict[str, List[str]] = defaultdict(list)
        for fn in blast_list:
            fi = self._func_info.get(fn, {})
            fpath = fi.get("file", "?")
            affected_files[fpath].append(fn)

        # Test dosyalari
        test_files = [
            f for f in affected_files if "test_" in Path(f).name or "/test" in f
        ]

        return {
            "function": func_name,
            "file": info["file"],
            "line": info["start_line"],
            "complexity": cc,
            "class_name": info.get("class_name", ""),
            "direct_downstream": len(downstream),
            "downstream": downstream[:20],
            "direct_upstream": len(upstream),
            "upstream": upstream[:20],
            "blast_radius": len(blast_list),
            "blast_radius_funcs": blast_list[:30],
            "risk_score": round(risk, 1),
            "risk_level": level,
            "affected_files": len(affected_files),
            "affected_files_detail": [
                {"file": f, "functions": funcs[:8], "count": len(funcs)}
                for f, funcs in sorted(
                    affected_files.items(), key=lambda x: -len(x[1])
                )[:10]
            ],
            "test_files": test_files,
            "recommendation": self._recommend(level, cc, blast_list),
        }

    def compare(self, func_a: str, func_b: str) -> Dict[str, Any]:
        """Iki fonksiyonun etkisini karsilastir."""
        ra = self.analyze(func_a)
        rb = self.analyze(func_b)
        return {
            "function_a": {
                "name": func_a,
                "risk": ra.get("risk_level", "?"),
                "blast": ra.get("blast_radius", 0),
            },
            "function_b": {
                "name": func_b,
                "risk": rb.get("risk_level", "?"),
                "blast": rb.get("blast_radius", 0),
            },
            "safer_to_change": (
                func_a
                if ra.get("blast_radius", 999) <= rb.get("blast_radius", 999)
                else func_b
            ),
        }

    def most_impactful(self, top_n: int = 10) -> List[Dict[str, Any]]:
        """Degistirilmesi en riskli fonksiyonlar (blast radius'a gore)."""
        if not self._loaded:
            return []

        ranked = []
        for fn in self._func_info:
            blast = len(self._bfs_upstream(fn)) - 1
            cc = self._func_info[fn]["complexity"]
            ranked.append(
                {
                    "function": fn,
                    "file": self._func_info[fn]["file"],
                    "complexity": cc,
                    "blast_radius": blast,
                    "risk_score": round(cc * blast, 1),
                }
            )

        ranked.sort(key=lambda x: x["risk_score"], reverse=True)
        return ranked[:top_n]

    def dependency_path(
        self, from_func: str, to_func: str, max_depth: int = 5
    ) -> Optional[List[str]]:
        """Iki fonksiyon arasindaki en kisa bagimlilik yolunu bul (BFS).

        Returns:
            [from_func, intermediate, ..., to_func] veya None.
        """
        if from_func not in self._func_info or to_func not in self._func_info:
            return None

        if from_func == to_func:
            return [from_func]

        # BFS
        queue = deque([(from_func, [from_func])])
        visited = {from_func}

        for _ in range(max_depth * 10):  # safety limit
            if not queue:
                break
            current, path = queue.popleft()
            if len(path) > max_depth:
                continue

            for neighbor in self._calls.get(current, set()):
                if neighbor == to_func:
                    return path + [neighbor]
                if neighbor not in visited and neighbor in self._func_info:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        return None

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _bfs_upstream(self, start: str) -> Set[str]:
        """BFS ile tum upstream fonksiyonlari bul."""
        visited = {start}
        queue = deque([start])
        while queue:
            current = queue.popleft()
            for caller in self._called_by.get(current, set()):
                if caller not in visited:
                    visited.add(caller)
                    queue.append(caller)
        return visited

    def _recommend(self, level: str, complexity: int, blast: List[str]) -> str:
        if "CRITICAL" in level:
            return (
                f"⚠️  HIGH RISK change! Affects {len(blast)} functions.\n"
                "1. Write comprehensive tests before changing.\n"
                "2. Consider backward-compatible refactor (add new, deprecate old).\n"
                "3. Use feature flags for gradual rollout.\n"
                "4. Review all {len(blast)} callers for compatibility."
            )
        elif "MEDIUM" in level:
            return (
                f"Moderate risk — affects {len(blast)} functions.\n"
                "1. Add/update unit tests for this function.\n"
                "2. Check direct callers for expected behavior.\n"
                "3. Consider interface/abstraction if coupling is high."
            )
        else:
            return (
                f"Low risk — affects only {len(blast)} functions.\n"
                "Safe to refactor. Standard testing sufficient."
            )
