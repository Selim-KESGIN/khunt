"""
BM25 Keyword Search Index.
Vektor aramasini (FAISS) keyword aramasiyla birlestirerek
hibrit arama (hybrid search) saglar.

Algoritma:
    1. BM25: keyword frekans + ters dokuman frekansi (IDF)
    2. Vector: FAISS cosine similarity
    3. RRF Fusion: score = Σ 1/(k + rank_i), k=60
    4. Final: RRF siralamasina gore top-k

Bellek kullanimi: ~1-5 MB / 10K chunk (sadece token index).

Kullanim:
    bm25 = BM25Index()
    bm25.index(chunks)
    results = bm25.search("authentication middleware", top_k=20)
"""

import logging
import math
import re
from collections import defaultdict
from typing import Any, Dict, List, Tuple

logger = logging.getLogger(__name__)


class BM25Index:
    """Basit BM25 implementasyonu (scikit-learn/rank_bm25 bagimsiz).

    Okapi BM25 formulü:
        score(D, Q) = Σ IDF(qᵢ) * (f(qᵢ,D) * (k1+1)) / (f(qᵢ,D) + k1*(1-b + b*|D|/avgdl))

    Args:
        k1: Term frekans doygunluk parametresi (varsayilan: 1.5).
        b:  Uzunluk normalizasyonu (varsayilan: 0.75).
    """

    def __init__(self, k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self._docs: List[List[str]] = []  # tokenize edilmis dokumanlar
        self._metadatas: List[Dict[str, Any]] = []  # chunk metadata
        self._doc_freq: Dict[str, int] = defaultdict(int)  # DF: kac dokumanda var
        self._avgdl: float = 0.0  # ortalama dokuman uzunlugu
        self._N: int = 0  # toplam dokuman sayisi
        self._built: bool = False

    # ------------------------------------------------------------------
    # Indexing
    # ------------------------------------------------------------------

    def index(self, metadatas: List[Dict[str, Any]]) -> None:
        """Chunk'lari BM25 index'ine ekle.

        Args:
            metadatas: Her biri 'text' alani iceren metadata listesi.
        """
        self._docs = []
        self._metadatas = []
        self._doc_freq = defaultdict(int)
        total_len = 0

        for meta in metadatas:
            tokens = self._tokenize(meta.get("text", ""))
            self._docs.append(tokens)
            self._metadatas.append(meta)
            total_len += len(tokens)

            # DF hesapla (her token bir kez sayilir)
            seen: set[str] = set()
            for t in tokens:
                if t not in seen:
                    self._doc_freq[t] += 1
                    seen.add(t)

        self._N = len(self._docs)
        self._avgdl = total_len / max(self._N, 1)
        self._built = True

        logger.info(
            f"BM25 index: {self._N} dokuman, "
            f"{len(self._doc_freq)} unique token, avgdl={self._avgdl:.1f}"
        )

    def add(self, metadatas: List[Dict[str, Any]]) -> None:
        """Mevcut index'e yeni chunk'lar ekle (incremental)."""
        for meta in metadatas:
            tokens = self._tokenize(meta.get("text", ""))
            self._docs.append(tokens)
            self._metadatas.append(meta)
            self._N += 1

            seen: set[str] = set()
            for t in tokens:
                if t not in seen:
                    self._doc_freq[t] += 1
                    seen.add(t)

        # avgdl guncelle
        total_len = sum(len(d) for d in self._docs)
        self._avgdl = total_len / max(self._N, 1)
        self._built = True

    # ------------------------------------------------------------------
    # Search
    # ------------------------------------------------------------------

    def search(self, query: str, top_k: int = 20) -> List[Tuple[int, float]]:
        """BM25 skoruna gore en iyi k dokumani dondur.

        Args:
            query: Arama sorgusu.
            top_k: Donulecek sonuc sayisi.

        Returns:
            List[(doc_index, bm25_score)] score'a gore azalan.
        """
        if not self._built:
            return []

        query_tokens = self._tokenize(query)
        scores = []

        for idx, doc_tokens in enumerate(self._docs):
            score = self._score(query_tokens, doc_tokens)
            if score > 0:
                scores.append((idx, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]

    def _score(self, query_tokens: List[str], doc_tokens: List[str]) -> float:
        """BM25 skorunu hesapla."""
        score = 0.0
        doc_len = len(doc_tokens)
        dl_factor = 1 - self.b + self.b * (doc_len / max(self._avgdl, 1))

        for token in set(query_tokens):
            df = self._doc_freq.get(token, 0)
            if df == 0:
                continue

            # IDF
            idf = math.log((self._N - df + 0.5) / (df + 0.5) + 1.0)

            # TF (term frequency)
            tf = doc_tokens.count(token)

            # BM25 skoru
            numerator = tf * (self.k1 + 1)
            denominator = tf + self.k1 * dl_factor
            score += idf * numerator / max(denominator, 0.001)

        return score

    # ------------------------------------------------------------------
    # Tokenizer
    # ------------------------------------------------------------------

    def _tokenize(self, text: str) -> List[str]:
        """Kod metnini token'lara ayir.

        Kod icin ozel tokenizasyon:
          - camelCase / snake_case bolme
          - Noktalama temizleme
          - Kisa token filtreleme
          - Lowercase
        """
        if not text:
            return []

        # CamelCase ve snake_case bol
        text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
        text = re.sub(r"_", " ", text)

        # Alfanumerik token'lar
        tokens = re.findall(r"[a-zA-Z0-9]{2,}", text.lower())

        # Stop words filtrele (en yaygin Ingilizce)
        stop = {
            "the",
            "is",
            "at",
            "which",
            "on",
            "in",
            "a",
            "an",
            "and",
            "or",
            "not",
            "but",
            "for",
            "with",
            "to",
            "from",
            "by",
            "of",
            "this",
            "that",
            "it",
            "be",
            "are",
            "was",
            "were",
            "has",
            "have",
            "do",
            "does",
            "will",
            "would",
            "can",
            "could",
            "should",
            "may",
            "might",
        }
        return [t for t in tokens if t not in stop and len(t) >= 2]

    # ------------------------------------------------------------------
    # I/O
    # ------------------------------------------------------------------

    @property
    def doc_count(self) -> int:
        """Return total document count."""
        return self._N

    def get_metadata(self, idx: int) -> Dict[str, Any]:
        """Index'teki pozisyona gore metadata getir."""
        if 0 <= idx < len(self._metadatas):
            return dict(self._metadatas[idx])
        return {}

    def to_dict(self) -> Dict[str, Any]:
        """BM25 index'i seri hale getir (JSON uyumlu).

        Returns:
            Index verilerini iceren dict (json.dump ile kaydedilebilir).
        """
        return {
            "k1": self.k1,
            "b": self.b,
            "docs": self._docs,
            "metadatas": self._metadatas,
            "doc_freq": dict(self._doc_freq),
            "avgdl": self._avgdl,
            "N": self._N,
            "built": self._built,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BM25Index":
        """Seri hale getirilmis BM25 index'ini geri yukle.

        Args:
            data: to_dict() ile kaydedilmis index verisi.

        Returns:
            Geri yuklenmis BM25Index instance.
        """
        instance = cls(k1=data["k1"], b=data["b"])
        instance._docs = data["docs"]
        instance._metadatas = data["metadatas"]
        instance._doc_freq = defaultdict(int, data["doc_freq"])
        instance._avgdl = data["avgdl"]
        instance._N = data["N"]
        instance._built = data["built"]
        return instance

    def save(self, path: str) -> None:
        """BM25 index'i diska kaydet (JSON).

        Args:
            path: Hedef dosya yolu (.json).
        """
        import json

        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False)
        logger.info(f"BM25 index saved: {path} ({self._N} docs)")

    @classmethod
    def load(cls, path: str) -> "BM25Index":
        """BM25 index'i diskten yukle (JSON).

        Args:
            path: Kaynak dosya yolu (.json).

        Returns:
            Yuklenmis BM25Index instance.
        """
        import json

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        instance = cls.from_dict(data)
        logger.info(f"BM25 index loaded: {path} ({instance._N} docs)")
        return instance
