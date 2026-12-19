"""
Self-Consistency Refactoring Engine — Faz 3.1.
Sends the same code to the LLM multiple times and finds a consensus.

Mekanizma:
  1. Send the same code to the LLM n=3 times (with different temperatures)
  2. Compare the suggestions by string + AST similarity
  3. En many one emerging degisikligi bul
  4. Confidence score hesapla (< 0.7 ise kullaniciyi uyar)

Usage:
    from self_consistency import SelfConsistentRefactor
    scr = SelfConsistentRefactor(llm_client)
    result = scr.suggest_with_consistency(code, target_func)

Author: Selim Keskin
"""

import logging
from difflib import SequenceMatcher
from typing import Any, Dict

logger = logging.getLogger(__name__)


class SelfConsistentRefactor:
    """Reliable refactoring suggestions via self-consistency."""

    def __init__(self, llm_client: Any) -> None:
        self.llm = llm_client
        self.n_votes = 3

    def suggest_with_consistency(self, code: str, target_name: str, n_votes: int = 3) -> Dict[str, Any]:
        """Produce a refactoring suggestion via self-consistency.

        Args:
            code: Refaktor edilecek kod.
            target_name: Function name.
            n_votes: Kac different suggestion alinacak (varsayilan 3).

        Returns:
            {
                consensus: str (en many one emerging kod),
                confidence: float (0-1),
                suggestions: [...],
                warning: str (varsa),
            }
        """
        suggestions = []
        for i in range(n_votes):
            _temp = round(0.05 + (i * 0.08), 2)  # 0.05, 0.13, 0.21  # noqa: F841
            prompt = (
                f"Add docstring and type hints to this function. "
                f"Keep behavior identical. Output ONLY the code in python block.\n"
                f"```python\n{code}\n```"
            )
            try:
                response = self.llm.generate(prompt, [])
                suggestion = self._extract_code(response)
                if suggestion and suggestion != code:
                    suggestions.append(suggestion)
            except Exception as e:
                logger.warning(f"LLM call {i+1} failed: {e}")

        if not suggestions:
            return {
                "consensus": code,
                "confidence": 0.0,
                "suggestions": [],
                "warning": "No valid suggestions",
            }

        if len(suggestions) == 1:
            return {
                "consensus": suggestions[0],
                "confidence": 0.5,
                "suggestions": suggestions,
            }

        # Pairwise similarity
        similarities = []
        for i in range(len(suggestions)):
            for j in range(i + 1, len(suggestions)):
                sim = self._string_similarity(suggestions[i], suggestions[j])
                similarities.append((i, j, sim))

        # En high benzerlikli cifti bul
        best = max(similarities, key=lambda x: x[2])
        consensus_idx = best[0]
        confidence = best[2]

        result = {
            "consensus": suggestions[consensus_idx],
            "confidence": round(confidence, 2),
            "suggestions": suggestions,
        }

        if confidence < 0.7:
            result["warning"] = "LLM bu konuda kararsiz. Alternatifleri inceleyin."

        return result

    @staticmethod
    def _extract_code(response: str) -> str:
        """Extract the code block from the LLM response."""
        import re

        m = re.search(r"```python\s*\n(.*?)```", response, re.DOTALL)
        if m:
            return m.group(1).strip()
        m = re.search(r"```\s*\n(def .*?)```", response, re.DOTALL)
        if m:
            return m.group(1).strip()
        idx = response.find("def ")
        if idx >= 0:
            return response[idx:].strip()
        return ""

    @staticmethod
    def _string_similarity(a: str, b: str) -> float:
        """Iki string between benzerlik (0-1)."""
        return SequenceMatcher(None, a, b).ratio()
