"""
Code Clone Detector — Faz 7.
Kopyala-yapistir kod tespiti, AST ve embedding tabanli.

Clone tipleri:
  Type 1: Birebir ayni kod (whitespace farki haric)
  Type 2: Ayni yapi, farkli degisken isimleri
  Semantic: Embedding cosine similarity > 0.95

Kullanim:
    cd = CloneDetector()
    cd.load_metadata("./data/code_metadata.json")
    clones = cd.detect_type1()
    clones = cd.detect_type2()
    similar = cd.find_semantic_similar("generate", top_n=5)
"""

import ast
import hashlib
import json
import logging
from collections import defaultdict
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class CloneDetector:
    """Cok seviyeli kod klonu tespit motoru."""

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

    # ------------------------------------------------------------------
    # Type 1: Exact structural clones (normalized whitespace)
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_ws(code: str) -> str:
        """Whitespace normalize et — tum bosluklari tek bosluga indirge."""
        lines = [item.strip() for item in code.split("\n")]
        return "\n".join(item for item in lines if item)

    @staticmethod
    def _hash_code(code: str) -> str:
        """Normalize edilmis kodun SHA256 hash'ini al."""
        normalized = CloneDetector._normalize_ws(code)
        return hashlib.sha256(normalized.encode()).hexdigest()

    def detect_type1(self, min_lines: int = 5) -> List[Dict[str, Any]]:
        """Type-1 clone: birebir ayni kod (whitespace normalize edilmis).

        Returns clone gruplari: ayni hash'e sahip kod parcalari.
        """
        if not self._loaded:
            return []

        hashes: Dict[str, list[Any]] = defaultdict(list)

        for ch in self._chunks:
            text = ch.get("text", "")
            lines = text.split("\n")
            if len(lines) < min_lines:
                continue
            h = self._hash_code(text)
            hashes[h].append(
                {
                    "file": ch.get("file", ""),
                    "function": ch.get("function_name", ""),
                    "start_line": ch.get("start_line", 0),
                    "end_line": ch.get("end_line", 0),
                    "line_count": len(lines),
                }
            )

        clusters = []
        for h, entries in hashes.items():
            if len(entries) >= 2:
                clusters.append(
                    {
                        "clone_hash": h[:16],
                        "clone_count": len(entries),
                        "total_lines": sum(e["line_count"] for e in entries),
                        "type": "Type-1 (identical)",
                        "instances": entries,
                    }
                )

        clusters.sort(key=lambda x: -x["total_lines"])
        return clusters

    # ------------------------------------------------------------------
    # Type 2: Structural clones (normalized variable names)
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_vars(code: str) -> str:
        """Degisken/fonksiyon isimlerini jenerik hale getir.

        Tum identifier'lari sirali olarak VAR_0, VAR_1, ... ile degistir.
        Boylece ayni yapidaki kodlar ayni hash'i alir.
        """
        import ast as ast_mod

        try:
            tree = ast_mod.parse(code)
        except SyntaxError:
            return code

        class VarNormalizer(ast_mod.NodeTransformer):
            def __init__(self) -> None:
                self.counter = 0
                self.var_map: Dict[str, str] = {}
                # Korunacak isimler (builtins, anahtar kelimeler)
                self.protected = {
                    "print",
                    "len",
                    "range",
                    "int",
                    "str",
                    "float",
                    "bool",
                    "list",
                    "dict",
                    "set",
                    "tuple",
                    "True",
                    "False",
                    "None",
                    "self",
                    "cls",
                    "super",
                    "Exception",
                    "ValueError",
                    "TypeError",
                    "KeyError",
                    "open",
                    "enumerate",
                    "zip",
                }

            def visit_Name(self, node: ast.Name) -> ast.Name:
                name = node.id
                if name in self.protected:
                    return node
                if name not in self.var_map:
                    self.var_map[name] = f"VAR_{self.counter}"
                    self.counter += 1
                return ast_mod.copy_location(
                    ast_mod.Name(id=self.var_map[name], ctx=node.ctx), node
                )

        try:
            normalized = VarNormalizer().visit(tree)
            return ast_mod.unparse(normalized)
        except Exception as e:
            logger.debug(f"_normalize_vars error: {e}", exc_info=True)
            return code

    def detect_type2(self, min_lines: int = 5) -> List[Dict[str, Any]]:
        """Type-2 clone: ayni yapi, farkli degisken isimleri."""
        if not self._loaded:
            return []

        hashes: Dict[str, list[Any]] = defaultdict(list)

        for ch in self._chunks:
            text = ch.get("text", "")
            lines = text.split("\n")
            if len(lines) < min_lines:
                continue
            normalized = self._normalize_vars(text)
            h = hashlib.sha256(normalized.encode()).hexdigest()
            hashes[h].append(
                {
                    "file": ch.get("file", ""),
                    "function": ch.get("function_name", ""),
                    "start_line": ch.get("start_line", 0),
                    "end_line": ch.get("end_line", 0),
                    "line_count": len(lines),
                }
            )

        clusters = []
        for h, entries in hashes.items():
            if len(entries) >= 2:
                # Type-1 ile cakismasin diye: en az bir instance'in
                # gercek kodu farkli olmali (var isimleri farkli)
                _unique_texts = set(  # noqa: F841
                    self._normalize_ws(ch.get("text", ""))
                    for ch in self._chunks
                    if self._hash_code(ch.get("text", "")) == h
                )
                # Eger normalizasyonsuz hash'ler farkliysa → Type 2
                unique_hashes = set(
                    self._hash_code(self._get_chunk_text(e)) for e in entries
                )
                clone_type = (
                    "Type-2 (structural)"
                    if len(unique_hashes) >= 2
                    else "Type-1 (identical)"
                )

                clusters.append(
                    {
                        "clone_hash": h[:16],
                        "clone_count": len(entries),
                        "total_lines": sum(e["line_count"] for e in entries),
                        "type": clone_type,
                        "instances": entries,
                    }
                )

        clusters.sort(key=lambda x: -x["total_lines"])
        return clusters

    def _get_chunk_text(self, entry: Dict[str, Any]) -> str:
        """Metadata'dan bir entry'nin kod metnini bul."""
        for ch in self._chunks:
            if ch.get("file") == entry.get("file") and ch.get(
                "start_line"
            ) == entry.get("start_line"):
                return str(ch.get("text", ""))
        return ""

    # ------------------------------------------------------------------
    # Semantic similarity (embedding-based)
    # ------------------------------------------------------------------

    def find_semantic_similar(
        self, func_name: str, top_n: int = 5, threshold: float = 0.8
    ) -> List[Dict[str, Any]]:
        """Embedding tabanli benzer fonksiyonlari bul.

        Cosine similarity > threshold olanlari dondurur.
        """
        try:
            from embedder import CodeEmbedder

            embedder = CodeEmbedder()
        except Exception:
            logger.debug("Embedder not available for semantic similarity")
            return []

        target_text = ""
        for ch in self._chunks:
            if ch.get("function_name") == func_name:
                target_text = ch.get("text", "")
                break

        if not target_text:
            return []

        try:
            target_vec = embedder.encode_single(target_text)  # type: ignore[attr-defined]
        except Exception as e:
            logger.debug(f"encode_single error: {e}", exc_info=True)
            return []

        results = []
        seen = {func_name}

        for ch in self._chunks:
            fn = ch.get("function_name", "")
            if not fn or fn in seen or fn.startswith("_"):
                continue
            seen.add(fn)
            try:
                sim_info = self._compute_sim(embedder, target_vec, ch, threshold)
            except Exception as e:
                logger.debug(f"semantic similarity error: {e}", exc_info=True)
                continue
            if sim_info:
                results.append(sim_info)

        results.sort(key=lambda x: -x["similarity"])
        return results[:top_n]

    def _compute_sim(
        self,
        embedder: Any,
        target_vec: Any,
        ch: Dict[str, Any],
        threshold: float,
    ) -> Optional[Dict[str, Any]]:
        import numpy as np

        other_text = ch.get("text", "")
        other_vec = embedder.encode_single(other_text)
        sim = float(
            np.dot(target_vec, other_vec)
            / (np.linalg.norm(target_vec) * np.linalg.norm(other_vec) + 1e-8)
        )
        if sim < threshold:
            return None
        return {
            "function": ch.get("function_name", ""),
            "file": ch.get("file", ""),
            "start_line": ch.get("start_line", 0),
            "similarity": round(sim, 3),
        }

    # ------------------------------------------------------------------
    # Clone Summary
    # ------------------------------------------------------------------

    def summary(self) -> Dict[str, Any]:
        """Clone analizi ozeti."""
        type1 = self.detect_type1()
        type2 = self.detect_type2()

        # Type 2'den Type 1 ile cakisanlari temizle
        type1_hashes = {c["clone_hash"] for c in type1}
        type2_only = [c for c in type2 if c["clone_hash"] not in type1_hashes]

        total_type1_instances = sum(c["clone_count"] for c in type1)
        total_type2_instances = sum(c["clone_count"] for c in type2_only)

        return {
            "type1_clusters": len(type1),
            "type1_total_instances": total_type1_instances,
            "type2_clusters": len(type2_only),
            "type2_total_instances": total_type2_instances,
            "total_redundant_lines": sum(c["total_lines"] for c in type1),
            "top_clones": (type1 + type2_only)[:10],
            "recommendation": (
                f"Found {len(type1)} Type-1 and {len(type2_only)} Type-2 clone clusters. "
                f"Consider extracting shared code into utility functions."
                if type1 or type2_only
                else "No significant clones detected."
            ),
        }
