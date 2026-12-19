"""
Smart Ranker — Ogrenme tabanli arama siralama.
Kullanici geri bildirimi ile arama sonuclarini iyilestirir.

Mekanizma:
  1. Kullanici arama yapar
  2. Sonuclardan birini "faydali" isaretler
  3. Sistem o chunk'in ozelliklerini ogrenir
  4. Sonraki aramalarda benzer chunk'lar yukseltilir

Ogrenilen ozellikler:
  - Dosya agirligi (hangi dosyalar daha cok ise yariyor)
  - Dil agirligi (python > markdown?)
  - Chunk tipi agirligi (function > class > module)
  - Keyword boost (hangi terimler onemli)

Kullanim:
    ranker = SmartRanker()
    ranker.load_feedback()
    results = ranker.rerank(raw_results, query)
"""

import json
import logging
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

FEEDBACK_PATH = "./data/feedback.json"


class SmartRanker:
    """Ogrenme tabanli arama siralayici.

    Basit ama etkili: kullanici hangi sonuclari begendiyse
    o dosyayi, o dildeki kodu, o chunk tipini yukseltir.
    """

    def __init__(self) -> None:
        self._file_scores: Dict[str, float] = defaultdict(lambda: 1.0)
        self._language_scores: Dict[str, float] = defaultdict(lambda: 1.0)
        self._type_scores: Dict[str, float] = defaultdict(lambda: 1.0)
        self._keyword_boost: Dict[str, float] = defaultdict(lambda: 1.0)
        self._total_feedback: int = 0
        self._loaded = False

    # ------------------------------------------------------------------
    # Feedback
    # ------------------------------------------------------------------

    def load_feedback(self, path: str = FEEDBACK_PATH) -> bool:
        """Onceki geri bildirimleri yukle."""
        try:
            with open(path) as f:
                data = json.load(f)
        except Exception as e:
            logger.debug(f"Feedback load failed: {e}")
            return False

        self._file_scores = defaultdict(lambda: 1.0, data.get("files", {}))
        self._language_scores = defaultdict(lambda: 1.0, data.get("languages", {}))
        self._type_scores = defaultdict(lambda: 1.0, data.get("types", {}))
        self._total_feedback = data.get("total", 0)
        self._loaded = True
        logger.info(f"Ranker: {self._total_feedback} feedback samples loaded")
        return True

    def save_feedback(self, path: str = FEEDBACK_PATH) -> None:
        """Geri bildirimleri kaydet."""
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            json.dump(
                {
                    "files": dict(self._file_scores),
                    "languages": dict(self._language_scores),
                    "types": dict(self._type_scores),
                    "total": self._total_feedback,
                },
                f,
                indent=2,
            )

    def record_feedback(self, result: Dict[str, Any], useful: bool = True) -> None:
        """Bir arama sonucu hakkinda geri bildirim kaydet.

        Args:
            result: Arama sonucu dict'i (file, language, chunk_type, text).
            useful: True = faydali, False = faydasiz.
        """
        if not result:
            return

        factor = 1.15 if useful else 0.95
        fpath = result.get("file", "")
        lang = result.get("language", "")
        ctype = result.get("chunk_type", "")

        if fpath:
            self._file_scores[fpath] *= factor
        if lang:
            self._language_scores[lang] *= factor
        if ctype:
            self._type_scores[ctype] *= factor

        # Keyword extraction
        text = result.get("text", "")
        keywords = self._extract_keywords(text)
        for kw in keywords:
            self._keyword_boost[kw] *= factor**0.5

        self._total_feedback += 1
        self.save_feedback()
        logger.debug(
            f"Feedback recorded: {fpath} ({lang}) → {'useful' if useful else 'not'}"
        )

    def record_batch(
        self, results: List[Dict[str, Any]], useful_indices: List[int]
    ) -> None:
        """Birden fazla sonucu toplu isaretle."""
        for i, r in enumerate(results):
            self.record_feedback(r, useful=(i in useful_indices))

    # ------------------------------------------------------------------
    # Rerank
    # ------------------------------------------------------------------

    def rerank(
        self, results: List[Dict[str, Any]], query: str = ""
    ) -> List[Dict[str, Any]]:
        """Sonuclari ogrenilmis agirliklarla yeniden sirala.

        Args:
            results: Ham arama sonuclari.
            query: Orijinal sorgu (keyword boost icin).

        Returns:
            Yeniden siralanmis sonuclar.
        """
        if not self._loaded or not self._total_feedback:
            return results

        scored = []
        for r in results:
            base = r.get("score", 0)
            file_boost = self._file_scores.get(r.get("file", ""), 1.0)
            lang_boost = self._language_scores.get(r.get("language", ""), 1.0)
            type_boost = self._type_scores.get(r.get("chunk_type", ""), 1.0)

            # Keyword boost
            text = r.get("text", "")
            kw_boost = 1.0
            if query:
                query_terms = set(query.lower().split())
                text_terms = set(text.lower().split())
                overlap = query_terms & text_terms
                if overlap:
                    kw_boost = sum(
                        self._keyword_boost.get(t, 1.0) for t in overlap
                    ) / max(len(overlap), 1)

            final = base * file_boost * lang_boost * type_boost * kw_boost
            scored.append((final, r))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [s[1] for s in scored]

    def get_stats(self) -> Dict[str, Any]:
        """Return ranking statistics."""
        return {
            "total_feedback": self._total_feedback,
            "top_files": sorted(
                [(f, round(s, 2)) for f, s in self._file_scores.items() if s > 1.0],
                key=lambda x: x[1],
                reverse=True,
            )[:5],
            "top_languages": sorted(
                [
                    (item, round(s, 2))
                    for item, s in self._language_scores.items()
                    if s > 1.0
                ],
                key=lambda x: x[1],
                reverse=True,
            )[:5],
        }

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """Metinden anahtar kelimeleri cikar."""
        import re

        words = re.findall(r"[a-zA-Z_]{3,}", text.lower())
        # En sik gecenler
        freq = Counter(words)
        # Stop words filtrele
        stop = {"the", "and", "for", "with", "from", "that", "this", "self", "none"}
        return [w for w, _ in freq.most_common(top_n) if w not in stop]
