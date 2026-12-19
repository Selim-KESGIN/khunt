"""
RAG Motoru v2 — Hibrit arama + LLM orkestrasyonu.
Incremental indexing, query history, Rich output.

Kullanim:
    engine = RAGEngine()
    engine.index("/path", incremental=True)
    engine.load_index()
    answer = engine.ask("How does auth work?", method="hybrid")
"""

import logging
import time
from typing import Any, Dict, List, Optional, Tuple

from config import get_config
from indexer import CodeIndexer
from llm_client import LLMClient
from output_formatter import OutputFormatter
from query_history import QueryHistory
from retriever import CodeRetriever

logger = logging.getLogger(__name__)


class RAGEngine:
    """Code-RAG motoru v2. Hibrit arama, LLM orkestrasyonu ve query tracking sunar.

    Dependency Injection ile baslangic:
        engine = RAGEngine(
            indexer=custom_indexer,
            retriever=custom_retriever,
        )
    """

    def __init__(
        self,
        indexer: Optional[CodeIndexer] = None,
        retriever: Optional[CodeRetriever] = None,
        llm: Optional[LLMClient] = None,
        history: Optional[QueryHistory] = None,
        fmt: Optional[OutputFormatter] = None,
    ) -> None:
        """
        RAGEngine instance oluşturur.

        Args:
            indexer: CodeIndexer instance (None ise varsayilan olusturulur)
            retriever: CodeRetriever instance (None ise varsayilan olusturulur)
            llm: LLMClient instance (None ise varsayilan olusturulur)
            history: QueryHistory instance (None ise varsayilan olusturulur)
            fmt: OutputFormatter instance (None ise varsayilan olusturulur)

        Attributes:
            cfg: Yapılandırma objesi
            indexer: CodeIndexer instance
            retriever: CodeRetriever instance
            llm: LLMClient instance
            history: QueryHistory instance
            fmt: OutputFormatter instance
        """
        self.cfg = get_config()
        self.indexer = indexer or CodeIndexer()
        self.retriever = retriever or CodeRetriever()
        self.llm = llm or LLMClient()
        self.history = history or QueryHistory()
        self.fmt = fmt or OutputFormatter()

        # Paylasimli referanslar (DI ile enjekte edilen objelerle uyumlu)
        self.retriever.embedder = self.indexer.embedder
        self.retriever.store = self.indexer.store
        self.retriever.bm25 = self.indexer.bm25

    # -- Index ----------------------------------------------------------

    def index(self, path: str, incremental: bool = False, **kw: Any) -> Dict[str, Any]:
        """
        Kod dizinini oluşturur veya günceller.

        Args:
            path: Dizine eklenecek kod dosyalarının yolu
            incremental: Mevcut dizini güncellemek için True
            **kw: CodeIndexer'a iletilen ek parametreler

        Returns:
            Dizine işleme sonucu

        Raises:
            ValueError: Geçersiz path parametresi
        """
        result = self.indexer.index(path, incremental=incremental, **kw)
        self.load_index()  # Ensure index is loaded
        return result

    def load_index(self) -> bool:
        """
        Mevcut dizini yükler.

        Returns:
            Başarılı ise True, başarısız ise False
        """
        return self.retriever.load_index()

    def stats(self) -> Dict[str, Any]:
        """
        Dizin istatistiklerini döndürür.

        Returns:
            Dizin metriklerini içeren Dict
        """
        return self.indexer.stats()

    # -- Search ---------------------------------------------------------

    def search(
        self,
        query: str,
        top_k: Optional[int] = None,
        method: str = "hybrid",
        language: Optional[str] = None,
    ) -> Tuple[List[Any], str, float]:
        """
        Kod parçacıklarını arar.

        Args:
            query: Arama sorgusu
            top_k: Döndürülecek maksimum sonuç sayısı
            method: Arama yöntemi (hybrid, vector, bm25)
            language: Dil filtresi

        Returns:
            Tuple: (results, method_used, elapsed_ms)
                - results: Bulunan kod parçacıkları
                - method_used: Kullanılan arama yöntemi
                - elapsed_ms: İşlem süresi (ms)

        Raises:
            ValueError: Geçersiz method parametresi
        """
        if not query:
            return [], method, 0.0

        t0 = time.time()
        results = self.retriever.search(
            query, top_k=top_k, method=method, language_filter=language
        )
        elapsed = (time.time() - t0) * 1000
        self.history.save(
            query=query,
            results_count=len(results),
            method=method,
            language=language,
            elapsed_ms=elapsed,
        )
        return results, method, elapsed

    # -- RAG ------------------------------------------------------------

    def ask(
        self,
        query: str,
        top_k: Optional[int] = None,
        language: Optional[str] = None,
        use_llm: bool = True,
        method: str = "hybrid",
    ) -> str:
        """
        Sorguya RAG tabanlı yanıt üretir.

        Args:
            query: Kullanıcı sorgusu
            top_k: Arama için maksimum sonuç sayısı
            language: Dil filtresi
            use_llm: LLM kullanmak için True
            method: Arama yöntemi

        Returns:
            LLM veya formatlanmış sonuç içeren string

        Raises:
            ValueError: LLM kullanılamıyorsa ve use_llm=True ise
        """
        if not query:
            return "Sorgu boş olamaz."

        chunks, method_used, elapsed = self.search(query, top_k, method, language)

        if not chunks:
            return "Index boş veya eşleşen kod bulunamadı.\nÖnce: python cli.py index /path/to/project"

        if not use_llm or not self.llm.is_available:
            result = self.retriever.format_results(chunks)
            result += f"\n\n[LLM devre dışı. LLM URL: {self.cfg.llm.base_url}]"
            return result

        return self.llm.generate(query, chunks, language=language)

    # -- Cleanup --------------------------------------------------------

    def close(self) -> None:
        """
        Kaynakları temizler ve kapatır.

        Raises:
            RuntimeError: Indexer kapatılamıyorsa
        """
        self.indexer.close()


# =============================================================================
# EnrichedContext — Faz A.3: RAG zenginlestirilmis baglam
# =============================================================================


class EnrichedContext:
    """RAG icin zenginlestirilmis baglam saglar.

    Her fonksiyon icin:
      - Kod parcasi
      - Test coverage bilgisi
      - Churn (degisim sikligi)
      - Author deneyimi
      - Bug gecmisi
      - Complexity trendi

    Kullanim:
        ec = EnrichedContext()
        ctx = ec.get_enriched_context("generate")
    """

    def __init__(self) -> None:
        """EnrichedContext oluşturur."""
        self.cfg = get_config()
        self._initialized = True

    def get_enriched_context(self, function_name: str) -> Dict[str, Any]:
        """Bir fonksiyon icin tum zengin baglami topla."""
        context: Dict[str, Any] = {"function": function_name}

        # 1. Kod
        try:
            import json

            with open(self.cfg.index.metadata_path, "r", encoding="utf-8") as f:
                metadata = json.load(f)
            for ch in metadata:
                if ch.get("function_name") == function_name:
                    context["code"] = ch.get("text", "")
                    context["file"] = ch.get("file", "")
                    context["complexity"] = ch.get("complexity", 0)
                    context["chunk_type"] = ch.get("chunk_type", "")
                    break
        except FileNotFoundError:
            logger.debug(f"Metadata file not found for {function_name}")
        except Exception as e:
            logger.warning(f"Metadata lookup failed for {function_name}: {e}")

        # 2. Test coverage
        try:
            from testgen import TestCoverage

            tc = TestCoverage()
            context["test_coverage"] = tc.get_function_coverage(function_name)
        except ImportError:
            context["test_coverage"] = {
                "has_tests": False,
                "test_count": 0,
                "error": "modul_kurulmamis",
            }
        except Exception as e:
            logger.warning(f"Test coverage lookup failed for {function_name}: {e}")
            context["test_coverage"] = {
                "has_tests": None,
                "test_count": None,
                "error": str(e),
            }

        # 3. Churn
        try:
            from git_intel import GitAnalytics

            ga = GitAnalytics()
            context["churn"] = ga.get_function_churn(function_name)
        except ImportError:
            context["churn"] = {
                "change_count": 0,
                "is_stable": True,
                "error": "modul_kurulmamis",
            }
        except Exception as e:
            logger.warning(f"Churn lookup failed for {function_name}: {e}")
            context["churn"] = {
                "change_count": None,
                "is_stable": None,
                "error": str(e),
            }

        # 4. Author experience
        try:
            if "file" in context:
                from git_intel import GitAnalytics

                ga = GitAnalytics()
                context["author"] = ga.get_author_experience(context["file"])
        except ImportError:
            context["author"] = {
                "experience_level": "unknown",
                "error": "modul_kurulmamis",
            }
        except Exception as e:
            logger.warning(f"Author experience lookup failed: {e}")
            context["author"] = {"experience_level": None, "error": str(e)}

        # 5. Bug history
        try:
            from bug_scanner import BugHistory

            bh = BugHistory()
            context["bug_history"] = bh.get_trend()
        except ImportError:
            context["bug_history"] = {"total_bugs": 0, "error": "modul_kurulmamis"}
        except Exception as e:
            logger.warning(f"Bug history lookup failed: {e}")
            context["bug_history"] = {"total_bugs": None, "error": str(e)}

        # 6. Complexity trend
        try:
            from insights import TrendAnalyzer

            ta = TrendAnalyzer()
            ta.load(self.cfg.index.metadata_path)
            context["complexity_trend"] = ta.get_complexity_trend(function_name)
        except ImportError:
            context["complexity_trend"] = {
                "trend": "unknown",
                "error": "modul_kurulmamis",
            }
        except Exception as e:
            logger.warning(f"Complexity trend lookup failed for {function_name}: {e}")
            context["complexity_trend"] = {"trend": None, "error": str(e)}

        return context

    def get_enriched_summary(self, function_names: List[str]) -> List[Dict[str, Any]]:
        """Birden fazla fonksiyon icin zengin baglam ozeti."""
        return [self.get_enriched_context(fn) for fn in function_names]
