"""Dogal dilde dosya siralamasi — "bu soruyla ilgili dosyalar hangileri?"

E5 (23-10-2026): code_metadata.json chunk'lari + vektor benzerligi.

Embedding kaynak onceligi (kullanici dogrultusu 23-10 09:59):
    1) embed daemon :8091 (krag-v3 bge-m3-turkish-legal-selimkeskin;
       ZATEN GPU'da aktif — yenisini yukleme, HTTP ile kullan)
    2) surec ici CodeEmbedder (lib/embedder.py; daemon kapaliysa fallback,
       CUDA OOM'da adaptif batch daraltmali)

Chunk vektorleri (model_tag|icerik) hash'i ile `data/embed_cache.npy` +
`data/embed_keys.json` uzerinde orenaklanir: ilk sorgu maliyetini oder,
sonraki sorgular aninda doner. Model degisirse (daemon <--> surec ici)
anahtar uzayi degisir, eski vektorlar otomatik gecersiz sayilir.

Skorlama: cosinus benzerlik (vektorler L2-normalize -> nokta carpim).
Dosya skoru = o dosyanin chunk'lari icindeki MAKS skor (en guclu eslesme);
ek olarak top-3 chunk ortalamasi "tutarlilik" sinyali olarak raporlanir.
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
# Embedding kaynak metni ust siniri (karakter). p95 chunk ~4.1K karakter;
# 4096 kesim p99'u kapsar ve GPU aktivasyon bellegini sinirli tutar.
EMBED_MAX_CHAR = 4096
DAEMON_URL = "http://localhost:8091"
DAEMON_TIMEOUT = 3  # sn — /health sorgusu
EMBED_TIMEOUT = 300  # sn — /embed (2776 chunk ilk dolum ~30 sn)


class FileRanker:
    """Kod chunk embedding'lerine dayali dosya siralayici.

    Kullanim:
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
        self._embed_model = ""  # aktif embedding modeli etiketi (cache anahtari)

    # ------------------------------------------------------------------
    # Embedding kaynaklari
    # ------------------------------------------------------------------

    def _probe_daemon(self) -> Optional[Dict[str, Any]]:
        """embed daemon :8091 sagligi — yukluyse health dict'i, yoksa None."""
        try:
            req = urllib.request.Request(DAEMON_URL + "/health", method="GET")
            with urllib.request.urlopen(req, timeout=DAEMON_TIMEOUT) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if data.get("ok") and data.get("loaded"):
                return data
        except Exception:  # noqa: BLE001 — daemon yok/hata = fallback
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
            raise RuntimeError(f"daemon /embed hatasi: {data.get('hata')}")
        vecs = np.asarray(data["vectors"], dtype="float32")
        return vecs, str(data.get("model", "selimkeskin"))

    def _select_embed_model(self) -> Tuple[str, bool]:
        """Kaynak secimi: (model_etiketi, daemon_kullaniliyor)."""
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
        """Embedding kaynak metni: EMBED_MAX_CHAR'da kesilir (GPU bellegi limiti)."""
        return text[:EMBED_MAX_CHAR]

    @staticmethod
    def _hash(model: str, text: str) -> str:
        """(model|metin) hash'i — model degisince cache otomatik gecersiz."""
        return hashlib.sha256(
            f"{model}|{text[:EMBED_MAX_CHAR]}".encode("utf-8")
        ).hexdigest()[:16]

    def _load_meta(self) -> None:
        if self._meta_loaded:
            return
        if not self.meta_path.exists():
            raise FileNotFoundError(
                f"Metadata yok: {self.meta_path} (once `kscan index <proje>` calistirin)"
            )
        veri = json.loads(self.meta_path.read_text(encoding="utf-8"))
        if not isinstance(veri, list):
            raise ValueError(
                f"Metadata beklenen tip list, bulunan: {type(veri).__name__}"
            )
        self._chunks = [
            c for c in veri if isinstance(c, dict) and c.get("file") and c.get("text")
        ]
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
                # Key var ama vektor yok — tutarsiz, sifirla
                self._cache_keys = []
                self._cache_vecs = None
        self._cache_loaded = True

    def _save_cache(self) -> None:
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._keys_path.write_text(
            json.dumps(self._cache_keys, ensure_ascii=False), encoding="utf-8"
        )
        if self._cache_vecs is not None and len(self._cache_keys) > 0:
            np.save(str(self._vecs_path), self._cache_vecs)

    # ------------------------------------------------------------------
    # Ana islem
    # ------------------------------------------------------------------

    def rank(self, query: str, top: int = 10, min_score: float = 0.0) -> Dict[str, Any]:
        """Sorguyla en ilintili dosyalari sirala.

        Args:
            query: Dogal dil sorgusu (orn. "retry mantigi nerede?").
            top: Donuscek dosya sayisi.
            min_score: Alt sinir (0.0 = hepsi; 0.4+ = guclu eslesmeler).

        Returns:
            {soru, dosyalar: [{dosya, skor, tutarlilik, en_iyi_parca}],
             istatistik: {chunk, ornek/yeni, sure_sn, kaynak, model}}

        Raises:
            FileNotFoundError: Metadata yoksa.
            RuntimeError: Embedding kaynaklari calismiyorsa.
        """
        t0 = time.time()
        self._load_meta()

        if not self._chunks:
            return {
                "soru": query,
                "dosyalar": [],
                "istatistik": {"chunk": 0, "sure_sn": round(time.time() - t0, 2)},
            }

        # Kaynak secimi + (model|metin) anahtar uzayi
        model_tag, daemon = self._select_embed_model()
        self._embed_model = model_tag
        self._chunk_keys = [
            self._hash(model_tag, self._embed_text(c["text"])) for c in self._chunks
        ]
        self._load_cache()

        # Sorgu vektoru AYNI kaynaktan (ayni model = ayni uzay)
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
            raise RuntimeError("Vektor uretilemedi (kaynak ve orenek bos)")

        # Cosinus = nokta carpim (normalize vektorler)
        skorlar = self._cache_vecs[: len(self._chunk_keys)] @ q_vey

        # Dosya bazinda topla
        dosya_en_iyi: Dict[str, float] = {}
        dosya_skorlar: Dict[str, List[float]] = {}
        dosya_parca: Dict[str, int] = {}
        for i, skor in enumerate(skorlar):
            c = self._chunks[i]
            dosya = c["file"]
            if skor > dosya_en_iyi.get(dosya, -1.0):
                dosya_en_iyi[dosya] = float(skor)
                dosya_parca[dosya] = i
            dosya_skorlar.setdefault(dosya, []).append(float(skor))

        satirlar: List[Dict[str, Any]] = []
        for dosya, skor in dosya_en_iyi.items():
            if skor < min_score:
                continue
            s = sorted(dosya_skorlar[dosya], reverse=True)
            top3 = s[:3]
            tutarlilik = float(sum(top3) / len(top3))
            parca = self._chunks[dosya_parca[dosya]]
            snippet = " ".join(str(parca.get("text", "")).split())
            satirlar.append(
                {
                    "dosya": dosya,
                    "skor": round(skor, 4),
                    "tutarlilik": round(tutarlilik, 4),
                    "en_iyi_parca": {
                        "fonksiyon": parca.get("function_name")
                        or parca.get("class_name")
                        or "",
                        "baslangic_satir": int(parca.get("start_line") or 0),
                        "snippet": snippet[:SNIPPET_UZUNLUK],
                    },
                }
            )

        satirlar.sort(key=lambda d: d["skor"], reverse=True)
        return {
            "soru": query,
            "dosyalar": satirlar[:top],
            "istatistik": {
                "chunk": len(self._chunks),
                "toplam_dosya": len(dosya_en_iyi),
                "orenek_veya_yeni": f"{orenekten}/{len(eksik_idx)}",
                "kaynak": "daemon:8091" if daemon else "surec-ici",
                "model": model_tag,
                "sure_sn": round(time.time() - t0, 2),
            },
        }
