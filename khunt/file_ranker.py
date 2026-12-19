"""In natural language file ranking — "bu soruyla related files hangileri?"

E5 (23-10-2026): code_metadata.json chunk'lari + vector benzerligi.

Embedding source onceligi (kullanici dogrultusu 23-10 09:59):
    1) embed daemon :8091 (krag-v3 bge-m3-turkish-legal-selimkeskin;
       ALREADY ACTIVE on the GPU — do not load a second copy, use it over HTTP)
    2) process ici CodeEmbedder (lib/embedder.py; daemon kapaliysa fallback,
       CUDA OOM'da adaptif batch daraltmali)

Chunk vectors are cached by (model_tag|content) hash in `data/embed_cache.npy` +
`data/embed_keys.json` uzerinde orenaklanir: ilk query maliyetini oder,
next queries aninda doner. Model degisirse (daemon <--> process ici)
key uzayi degisir, old vectors otomatik invalid sayilir.

Skorlama: cosinus benzerlik (vectors L2-normalize -> nokta carpim).
Dosya score = o dosyanin chunk'lari icindeki MAKS score (en guclu eslesme);
ek olarak top-3 chunk ortalamasi "tutarlilik" sinyali olarak raporlanir.

Author: Selim Keskin
"""

from __future__ import annotations

import hashlib
import json
import time
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

CACHE_KEYS_NAME = "embed_keys.json"
CACHE_VECS_NAME = "embed_cache.npy"
SNIPPET_UZUNLUK = 120
# Embedding source metni ust siniri (karakter). p95 chunk ~4.1K karakter;
# The 4096 truncation covers p99 and keeps GPU activation memory bounded.
EMBED_MAX_CHAR = 4096
DAEMON_URL = "http://localhost:8091"
DAEMON_TIMEOUT = 3  # sn — /health query
EMBED_TIMEOUT = 300  # sn — /embed (2776 chunk ilk dolum ~30 sn)


class FileRanker:
    """Kod chunk embedding'lerine dayali file siralayici.

    Usage:
        ranker = FileRanker("./data/code_metadata.json")
        sonuc = ranker.rank("retry mantigi nerede?", top=10)
    """

    def __init__(self, meta_path: str = "./data/code_metadata.json") -> None:
        self.meta_path = Path(meta_path)
        self.cache_dir = self.meta_path.parent
        self._keys_path = self.cache_dir / CACHE_KEYS_NAME
        self._vecs_path = self.cache_dir / CACHE_VECS_NAME
        self._cache_keys: List[str] = []
        self._cache_vecs: Optional[np.ndarray] = None
        self._chunks: List[Dict[str, Any]] = []
        self._chunk_keys: List[str] = []
        self._embedder: Optional[Any] = None
        self._meta_loaded = False
        self._cache_loaded = False
        self._embed_model = ""  # active embedding modeli etiketi (cache key)

    # ------------------------------------------------------------------
    # Embedding sources
    # ------------------------------------------------------------------

    def _probe_daemon(self) -> Optional[Dict[str, Any]]:
        """Health of the embed daemon on :8091 — a health dict when loaded, else None."""
        try:
            req = urllib.request.Request(DAEMON_URL + "/health", method="GET")
            with urllib.request.urlopen(req, timeout=DAEMON_TIMEOUT) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if data.get("ok") and data.get("loaded"):
                return data
        except Exception:  # noqa: BLE001 — daemon none/error = fallback
            pass
        return None

    def _embed_via_daemon(self, texts: List[str]) -> Tuple[np.ndarray, str]:
        """Daemon POST /embed — (N,1024) float32 + model etiketi doner."""
        body = json.dumps({"texts": texts}).encode("utf-8")
        req = urllib.request.Request(
            DAEMON_URL + "/embed",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=EMBED_TIMEOUT) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if not data.get("ok"):
            raise RuntimeError(f"daemon /embed error: {data.get('error')}")
        vecs = np.asarray(data["vectors"], dtype="float32")
        return vecs, str(data.get("model", "selimkeskin"))

    def _select_embed_model(self) -> Tuple[str, bool]:
        """Source secimi: (model_etiketi, daemon_kullaniliyor)."""
        health = self._probe_daemon()
        if health:
            return str(health.get("model", "selimkeskin")), True
        from config import get_config

        return str(get_config().embedder.model_name), False

    def _get_embedder(self) -> Any:
        if self._embedder is None:
            from embedder import CodeEmbedder

            self._embedder = CodeEmbedder()
        return self._embedder

    # ------------------------------------------------------------------
    # Icerik
    # ------------------------------------------------------------------

    @staticmethod
    def _embed_text(text: str) -> str:
        """Embedding source metni: EMBED_MAX_CHAR'da kesilir (GPU cache limiti)."""
        return text[:EMBED_MAX_CHAR]

    @staticmethod
    def _hash(model: str, text: str) -> str:
        """(model|metin) hash'i — model degisince cache otomatik invalid."""
        return hashlib.sha256(f"{model}|{text[:EMBED_MAX_CHAR]}".encode("utf-8")).hexdigest()[:16]

    def _load_meta(self) -> None:
        if self._meta_loaded:
            return
        if not self.meta_path.exists():
            raise FileNotFoundError(f"Metadata none: {self.meta_path} (once `khunt index <proje>` run)")
        veri = json.loads(self.meta_path.read_text(encoding="utf-8"))
        if not isinstance(veri, list):
            raise ValueError(f"Metadata beklenen tip list, bulunan: {type(veri).__name__}")
        self._chunks = [c for c in veri if isinstance(c, dict) and c.get("file") and c.get("text")]
        self._meta_loaded = True

    def _load_cache(self) -> None:
        if self._cache_loaded:
            return
        if self._keys_path.exists():
            self._cache_keys = json.loads(self._keys_path.read_text(encoding="utf-8"))
        else:
            self._cache_keys = []
        if self._cache_keys:
            if self._vecs_path.exists():
                self._cache_vecs = np.load(str(self._vecs_path))
            else:
                # Key exists but the vector is None — inconsistent, reset
                self._cache_keys = []
                self._cache_vecs = None
        self._cache_loaded = True

    def _save_cache(self) -> None:
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._keys_path.write_text(json.dumps(self._cache_keys, ensure_ascii=False), encoding="utf-8")
        if self._cache_vecs is not None and len(self._cache_keys) > 0:
            np.save(str(self._vecs_path), self._cache_vecs)

    # ------------------------------------------------------------------
    # Main operation
    # ------------------------------------------------------------------

    def rank(self, query: str, top: int = 10, min_score: float = 0.0) -> Dict[str, Any]:
        """Sorguyla en ilintili files sirala.

        Args:
            query: Natural language query (orn. "retry mantigi nerede?").
            top: Donuscek file sayisi.
            min_score: Alt sinir (0.0 = hepsi; 0.4+ = guclu eslesmeler).

        Returns:
            {question, files: [{file, score, tutarlilik, en_iyi_parca}],
             istatistik: {chunk, ornek/new, sure_sn, source, model}}

        Raises:
            FileNotFoundError: when metadata is missing.
            RuntimeError: Embedding sources calismiyorsa.
        """
        t0 = time.time()
        self._load_meta()

        if not self._chunks:
            return {
                "question": query,
                "files": [],
                "istatistik": {"chunk": 0, "sure_sn": round(time.time() - t0, 2)},
            }

        # Source secimi + (model|metin) key uzayi
        model_tag, daemon = self._select_embed_model()
        self._embed_model = model_tag
        self._chunk_keys = [self._hash(model_tag, self._embed_text(c["text"])) for c in self._chunks]
        self._load_cache()

        # Query vector Same from source (same model = same uzay)
        if daemon:
            q_vey = self._embed_via_daemon([query])[0][0]
        else:
            q_vey = self._get_embedder().encode_query(query)

        # Orenekte olmayan chunk'lari vektorlestir
        cache_kume = set(self._cache_keys)
        eksik_idx = [i for i, k in enumerate(self._chunk_keys) if k not in cache_kume]
        if eksik_idx:
            metinler = [self._embed_text(self._chunks[i]["text"]) for i in eksik_idx]
            if daemon:
                yeni_vey, model_tag = self._embed_via_daemon(metinler)
            else:
                yeni_vey = self._get_embedder().encode_code(metinler)
            if self._cache_vecs is None or len(self._cache_keys) == 0:
                self._cache_vecs = yeni_vey
            else:
                self._cache_vecs = np.vstack([self._cache_vecs, yeni_vey])
            self._cache_keys.extend(self._chunk_keys[i] for i in eksik_idx)
            self._save_cache()
        orenekten = len(self._chunks) - len(eksik_idx)

        if self._cache_vecs is None:
            raise RuntimeError("Vector uretilemedi (source ve orenek empty)")

        # Cosinus = nokta carpim (normalize vectors)
        scores = self._cache_vecs[: len(self._chunk_keys)] @ q_vey

        # Dosya bazinda topla
        dosya_en_iyi: Dict[str, float] = {}
        dosya_skorlar: Dict[str, List[float]] = {}
        dosya_parca: Dict[str, int] = {}
        for i, score in enumerate(scores):
            c = self._chunks[i]
            file = c["file"]
            if score > dosya_en_iyi.get(file, -1.0):
                dosya_en_iyi[file] = float(score)
                dosya_parca[file] = i
            dosya_skorlar.setdefault(file, []).append(float(score))

        satirlar: List[Dict[str, Any]] = []
        for file, score in dosya_en_iyi.items():
            if score < min_score:
                continue
            s = sorted(dosya_skorlar[file], reverse=True)
            top3 = s[:3]
            tutarlilik = float(sum(top3) / len(top3))
            piece = self._chunks[dosya_parca[file]]
            snippet = " ".join(str(piece.get("text", "")).split())
            satirlar.append(
                {
                    "file": file,
                    "score": round(score, 4),
                    "tutarlilik": round(tutarlilik, 4),
                    "en_iyi_parca": {
                        "function": piece.get("function_name") or piece.get("class_name") or "",
                        "baslangic_satir": int(piece.get("start_line") or 0),
                        "snippet": snippet[:SNIPPET_UZUNLUK],
                    },
                }
            )

        satirlar.sort(key=lambda d: d["score"], reverse=True)
        return {
            "question": query,
            "files": satirlar[:top],
            "istatistik": {
                "chunk": len(self._chunks),
                "toplam_dosya": len(dosya_en_iyi),
                "orenek_veya_yeni": f"{orenekten}/{len(eksik_idx)}",
                "source": "daemon:8091" if daemon else "process-ici",
                "model": model_tag,
                "sure_sn": round(time.time() - t0, 2),
            },
        }
