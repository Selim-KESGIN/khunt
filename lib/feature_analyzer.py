"""
Feature-Based Code Quality Analyzer — Faz 4.
Projeyi feature'lara (auth, api, db vb) bolup her birinin saglik raporunu cikarir.

Feature tespiti:
  1. Dizin yapisindan (auth/, api/, db/ gibi alt dizinler)
  2. Dosya isminden (auth_*, *_api.py pattern'leri)
  3. Import iliskilerinden (hangi moduller birbiriyle baglantili)

Kullanim:
    fa = FeatureAnalyzer()
    fa.load("./data/code_metadata.json")
    features = fa.detect_features()
    for f in features:
        print(fa.feature_health(f))
"""

import json
import logging
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set

logger = logging.getLogger(__name__)

# Feature pattern'leri: dizin/dosya adindaki anahtar kelimeler → feature adi
FEATURE_KEYWORDS = {
    "auth": ["auth", "login", "token", "jwt", "oauth", "session"],
    "api": ["api", "server", "endpoint", "rest", "graphql", "http"],
    "database": ["db", "database", "sql", "mongo", "redis", "storage", "query"],
    "search": ["search", "index", "vector", "embed", "bm25", "faiss", "retrieve"],
    "analysis": ["review", "bug", "pattern", "insight", "xref", "impact", "architect"],
    "cli": ["cli", "repl", "command", "argparse", "console"],
    "llm": ["llm", "rag", "prompt", "model", "generate", "infer"],
    "config": ["config", "env", "settings", "profile"],
    "testing": ["test", "mock", "fixture", "assert"],
    "docs": ["doc", "autodoc", "markdown", "readme"],
}


class FeatureAnalyzer:
    """Feature bazinda kod kalitesi analizi."""

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_file: Dict[str, list[Any]] = defaultdict(list)
        self._loaded = False

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False
        self._by_file.clear()
        for ch in self._chunks:
            self._by_file[ch.get("file", "")].append(ch)
        self._loaded = True
        return True

    def detect_features(self) -> Dict[str, List[str]]:
        """Projedeki feature'lari tespit et."""
        if not self._loaded:
            return {}
        features: Dict[str, List[str]] = defaultdict(list)
        for fpath in self._by_file:
            fname = Path(fpath).stem.lower()
            fdir = str(Path(fpath).parent).lower()
            for feature, keywords in FEATURE_KEYWORDS.items():
                if any(kw in fname for kw in keywords) or any(
                    kw in fdir for kw in keywords
                ):
                    features[feature].append(fpath)
                    break
        return dict(features)

    def feature_health(self, feature: str) -> Dict[str, Any]:
        """Belirli bir feature'in saglik raporu."""
        features = self.detect_features()
        files = features.get(feature, [])
        if not files:
            return {"error": f"Feature '{feature}' bulunamadi"}

        total_cc = 0
        total_funcs = 0
        total_lines = 0
        bugs = 0

        for fpath in files:
            for ch in self._by_file.get(fpath, []):
                if ch.get("function_name"):
                    total_funcs += 1
                    total_cc += ch.get("complexity", 0)
                    total_lines += ch.get("end_line", 0) - ch.get("start_line", 0)

        avg_cc = round(total_cc / max(total_funcs, 1), 1)
        score = max(0, min(100, 100 - avg_cc * 2 - bugs * 3))

        return {
            "feature": feature,
            "files": len(files),
            "functions": total_funcs,
            "total_lines": total_lines,
            "avg_complexity": avg_cc,
            "score": round(score, 1),
            "grade": (
                "A"
                if score >= 85
                else "B" if score >= 70 else "C" if score >= 55 else "D"
            ),
        }

    def feature_comparison(self) -> List[Dict[str, Any]]:
        """Tum feature'lari karsilastir."""
        features = self.detect_features()
        results = []
        for f in features:
            health = self.feature_health(f)
            if "error" not in health:
                results.append(health)
        results.sort(key=lambda x: x["score"], reverse=True)
        return results

    def cross_feature_deps(self) -> Dict[str, List[str]]:
        """Feature'lar arasi bagimlilik analizi."""
        features = self.detect_features()
        feature_files = {}
        for f, files in features.items():
            feature_files[f] = {Path(fp).stem for fp in files}

        stem_to_features = defaultdict(set)
        for f, stems in feature_files.items():
            for stem in stems:
                stem_to_features[stem].add(f)

        deps: Dict[str, Set[str]] = defaultdict(set)
        for f, files in features.items():
            for fpath in files:
                for ch in self._by_file.get(fpath, []):
                    for imp in ch.get("imports", []):
                        base = imp.split(".")[0]
                        for other_f in stem_to_features.get(base, set()):
                            if other_f != f:
                                deps[f].add(other_f)
        return {k: sorted(v) for k, v in deps.items()}
