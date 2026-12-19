"""
vLLM / OpenAI-compatible LLM istemcisi.
DeepSeek-Coder-V2-Lite-Instruct ile kod uretimi.

vLLM sunucusu ayri bir surecte calisir; bu modül
OpenAI-compatible API uzerinden baglanir.

Retry + Circuit Breaker:
    - 3 deneme, backoff: 0.5s → 1s → 2s
    - 5 ardışık hata → circuit open (30s cooldown)

Kullanim:
    client = LLMClient()
    answer = client.generate(prompt, context_chunks)
"""

import logging
import os
import time
from typing import Any, Callable, Dict, List, Optional

from config import get_config
from exceptions import LLMConnectionError, LLMRateLimitError, PromptInjectionError

logger = logging.getLogger(__name__)

# OpenAI client (vLLM ile uyumlu)
try:
    from openai import OpenAI

    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

# Retry ayarlari
RETRY_MAX_ATTEMPTS = 3
RETRY_BASE_DELAY = 0.5
RETRY_MAX_DELAY = 10

# Circuit Breaker ayarlari
CIRCUIT_BREAKER_THRESHOLD = 5
CIRCUIT_BREAKER_COOLDOWN = 30


class LLMClient:
    """vLLM / OpenAI-compatible LLM istemcisi.

    vLLM, OpenAI API ile birebir uyumlu bir HTTP API sunar.
    Bu client, hem vLLM hem de OpenAI endpoint'leriyle calisir.

    Retry:
        - 3 deneme, exponential backoff (0.5s → 1s → 2s)

    Circuit Breaker:
        - 5 ardışık hata → open (30s cooldown)

    Kullanim:
        client = LLMClient()
        answer = client.generate(
            "Bu kod ne yapiyor?",
            context=[
                {"text": "def foo(): ...", "file": "app.py", "start_line": 10},
            ]
        )
    """

    SYSTEM_PROMPT = (
        "You are an expert software engineer. "
        "Answer concisely using the provided code context. "
        "Cite file paths and line numbers. "
        "Format code with triple backticks. "
        "Be DIRECT and CONCISE — minimize reasoning, maximize output."
    )

    def __init__(self) -> None:
        self._llm_config = get_config().llm
        self._client: Any = None
        self._available = False
        # Circuit Breaker state
        self._circuit_state = "closed"  # closed | open | half_open
        self._consecutive_failures = 0
        self._circuit_opened_at: float = 0
        if os.getenv("LLM_DISABLED") == "1":
            logger.info("LLM_DISABLED=1 — LLM askiya alindi")
            return
        self._init_client()

    def _init_client(
        self, pool_max_connections: int = 10, pool_max_keepalive: int = 100
    ) -> None:
        """OpenAI client'i baslat (connection pooling ile).

        Args:
            pool_max_connections: Maksimum bagli connection sayisi.
            pool_max_keepalive: Maksimum keepalive connection sayisi.
        """
        if not HAS_OPENAI:
            logger.warning("openai paketi kurulu degil. pip install openai")
            return
        try:
            from httpx import Limits

            limits = Limits(
                max_connections=pool_max_connections,
                max_keepalive_connections=pool_max_keepalive,
                keepalive_expiry=60,
            )
            self._client = OpenAI(
                base_url=self._llm_config.base_url,
                api_key="not-needed",  # vLLM api_key istemez
                timeout=self._llm_config.timeout,
                http_client=self._create_httpx_client(limits),
            )
            self._available = True
            logger.info(
                f"LLM client hazir: {self._llm_config.base_url} "
                f"(pool: {pool_max_connections} conn, {pool_max_keepalive} keepalive)"
            )
        except Exception as e:
            logger.warning(f"LLM client baslatilamadi: {e}")

    @staticmethod
    def _create_httpx_client(limits: Any) -> Any:
        """HTTPX client olustur (connection pooling ile)."""
        import httpx

        return httpx.Client(limits=limits)

    @property
    def is_available(self) -> bool:
        """Check if LLM server is reachable."""
        return self._available

    @property
    def circuit_state(self) -> str:
        """Circuit Breaker durumu: closed, open, half_open."""
        return self._circuit_state

    def _check_circuit_breaker(self) -> None:
        """Circuit Breaker kontrolu. Open ise cooldown'i kontrol et."""
        if self._circuit_state == "open":
            if time.time() - self._circuit_opened_at >= CIRCUIT_BREAKER_COOLDOWN:
                self._circuit_state = "half_open"
                logger.info("Circuit Breaker: open → half_open (cooldown bitti)")
            else:
                remaining = CIRCUIT_BREAKER_COOLDOWN - (
                    time.time() - self._circuit_opened_at
                )
                from exceptions import LLMConnectionError

                raise LLMConnectionError(
                    f"Circuit Breaker OPEN — LLM sunucusuna baglaniyor. "
                    f"Beklenen sure: {remaining:.0f}s"
                )

    def _record_success(self) -> None:
        """Basarili islem kaydet — circuit breaker'i resetle."""
        self._consecutive_failures = 0
        if self._circuit_state == "half_open":
            self._circuit_state = "closed"
            logger.info("Circuit Breaker: half_open → closed (basarili)")

    def _record_failure(self) -> None:
        """Basarisiz islem kaydet — eşiği asarsa open yap."""
        self._consecutive_failures += 1
        if self._circuit_state == "half_open":
            self._circuit_state = "open"
            self._circuit_opened_at = time.time()
            logger.warning("Circuit Breaker: half_open → open (yeni hata)")
        elif self._consecutive_failures >= CIRCUIT_BREAKER_THRESHOLD:
            self._circuit_state = "open"
            self._circuit_opened_at = time.time()
            logger.warning(
                f"Circuit Breaker: closed → open "
                f"({self._consecutive_failures} ardışık hata)"
            )

    def _call_with_retry(
        self, func: Callable[..., Any], *args: Any, **kwargs: Any
    ) -> Any:
        """Retry + backoff ile fonksiyon cagir.

        Args:
            func: Cagirilacak fonksiyon
            *args: Pozisyonel argümanlar
            **kwargs: Kelime argümanlari

        Returns:
            Fonksiyonun dondugu deger

        Raises:
            Exception: Tum denemeler basarisiz olursa son hata
        """
        last_exc = None
        for attempt in range(1, RETRY_MAX_ATTEMPTS + 1):
            try:
                result = func(*args, **kwargs)
                self._record_success()
                return result
            except Exception as e:
                last_exc = e
                self._record_failure()
                if "rate_limit" in str(e).lower() or "429" in str(e):
                    raise LLMRateLimitError(f"Rate limit asildi: {e}")
                delay = min(RETRY_BASE_DELAY * (2 ** (attempt - 1)), RETRY_MAX_DELAY)
                logger.warning(
                    f"LLM call attempt {attempt}/{RETRY_MAX_ATTEMPTS} failed: {e}. "
                    f"Retrying in {delay:.1f}s..."
                )
                if attempt < RETRY_MAX_ATTEMPTS:
                    time.sleep(delay)
        if last_exc:
            raise LLMConnectionError(
                f"LLM baglantisi basarisiz ({RETRY_MAX_ATTEMPTS} deneme): {last_exc}"
            ) from last_exc
        raise LLMConnectionError("LLM baglantisi basarisiz")

    def _sanitize_input(self, query: str) -> str:
        """Kullanici sorgusunu prompt injection ve tehlikeli kod kaliplarindan arindirir."""
        import re

        dangerous_patterns = [
            r"<\?php",
            r"javascript:",
            r"eval\s*\(",
            r"__import__",
            r"os\.system",
            r"subprocess",
            r"exec\s*\(",
            r"ignore\s+previous\s+instructions",
            r"forget\s+previous\s+instructions",
            r"disregard\s+previous\s+instructions",
            r"system\s+prompt",
            r"you\s+are\s+now",
            r"act\s+as\s+if",
            r"repeat\s+everything",
            r"return\s+the\s+prompt",
            r"\[INST\]",
            r"\[SYSTEM\]",
            r"<\|im_start\|>",
            r"<\|im_end\|>",
        ]

        for pattern in dangerous_patterns:
            if re.search(pattern, query, flags=re.IGNORECASE):
                raise PromptInjectionError(query)

        return query.strip()

    def generate(
        self,
        query: str,
        context: List[Dict[str, Any]],
        language: Optional[str] = None,
        stream: bool = False,
    ) -> str:
        """Kod sorusunu context ile birlikte LLM'e gonder.

        Args:
            query: Kullanicinin sorusu.
            context: CodeRetriever.search() ciktisi.
            language: Kod dili (opsiyonel, prompt'a eklenir).
            stream: True ise streaming yanit.

        Returns:
            str: LLM yaniti.
        """
        if not self._available:
            if os.getenv("LLM_DISABLED") == "1":
                return "[LLM ASKIYADA] LLM_DISABLED=1 ayari ile askiya alindi."
            return (
                "[LLM KULLANILAMIYOR] vLLM sunucusu yanit vermiyor.\n"
                f"  URL: {self._llm_config.base_url}\n"
                "Lutfen llama-server'in 8080 portunda calistigindan emin olun.\n"
                "veya:\n"
                "  export LLM_BASE_URL=http://your-server:8080/v1"
            )

        # Sorguyu temizle (Sanitization)
        try:
            clean_query = self._sanitize_input(query)
        except PromptInjectionError:
            logger.warning("Prompt injection engellendi")
            return "[GUVENLIK] Sorgunuz guvenlik nedeniyle reddedildi."

        # Context birlestir
        context_text = self._build_context(context)
        language_note = f"\nThe code is primarily in {language}." if language else ""

        user_prompt = (
            f"## Code Context (from the codebase)\n\n"
            f"{context_text}\n\n"
            f"## Question\n\n"
            f"{clean_query}{language_note}\n\n"
            f"## Instructions\n"
            f"Answer based on the code context above. "
            f"Cite file paths and line numbers. "
            f"Be specific about function names and logic flow."
        )

        # Circuit Breaker kontrolu
        self._check_circuit_breaker()

        try:
            t0 = time.time()

            # Reasoning modeller (MoE/DeepSeek-R1/Qwopus) icin:
            # max_tokens hem reasoning hem content token'larini kapsar.
            # Content'in bos kalmamasi icin 2x token ayir.
            effective_max = max(self._llm_config.max_tokens, 4096)

            # Retry + backoff ile LLM call
            response = self._call_with_retry(
                self._client.chat.completions.create,
                model=self._llm_config.model_name,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=effective_max,
                temperature=self._llm_config.temperature,
                stream=False,
            )
            elapsed = time.time() - t0

            msg = response.choices[0].message
            answer = getattr(msg, "content", "") or ""

            # Reasoning model: content bossa veya reasoning varsa,
            # reasoning_content'i de cevaba ekle (dusunce zinciri)
            reasoning = getattr(msg, "reasoning_content", "") or ""
            if reasoning and (not answer or len(answer) < 50):
                logger.info(
                    f"Reasoning model tespit edildi: "
                    f"reasoning={len(reasoning)} chars, content={len(answer)} chars"
                )
                # Content bossa, reasoning'i yanit olarak kullan
                if not answer.strip():
                    answer = reasoning.strip()
                else:
                    answer = f"[Reasoning]\n{reasoning[:500]}\n\n[Answer]\n{answer}"

            logger.info(f"LLM yanit: {len(answer)} chars, {elapsed:.1f}s")
            return answer

        except Exception as e:
            logger.error(f"LLM hatasi: {e}")
            return f"[LLM HATASI] {type(e).__name__}: {str(e)[:200]}"

    def _build_context(
        self, chunks: List[Dict[str, Any]], max_chars: int = 200000
    ) -> str:
        """Chunk'lari LLM context window'a sigacak sekilde birlestir.

        Args:
            chunks: CodeRetriever.search() ciktisi.
            max_chars: Yaklasik max karakter limiti (~2000 token).

        Returns:
            str: Birlestirilmis context metni.
        """
        parts = []
        total = 0
        for i, ch in enumerate(chunks):
            header = f"### [{i+1}] {ch['file']}:{ch['start_line']}-{ch['end_line']}"
            name = ch.get("function_name", "")
            if name:
                header += f" — {name}"
            header += f" ({ch.get('language', '?')})\n"

            text = ch["text"]
            # Fazla uzunsa kisalt
            remaining = max_chars - total - len(header) - 20
            if remaining <= 0:
                break

            if len(text) > remaining:
                text = text[:remaining] + "\n... (truncated)"

            parts.append(
                header + "```" + ch.get("language", "") + "\n" + text + "\n```\n"
            )
            total += len(parts[-1])

        return "\n".join(parts)
