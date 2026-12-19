"""
Code-RAG Pro — Service Registry.

Singleton manager for all analysis services. Each service is created once
olusturulup load edilir; next isteklerde same instance kullanilir.

Usage:
    from services import get_services
    svcs = get_services()
    bugs = svcs.bug_scanner.summary()

Author: Selim Keskin
"""

from typing import Optional

from analyzer_context import AnalyzerContext
from benchmark import BenchmarkRunner
from bug_scanner import BugScanner
from clone_detector import CloneDetector
from dashboard import HealthDashboard
from feature_analyzer import FeatureAnalyzer
from git_intel import GitAnalytics
from insights import Insights, TrendAnalyzer
from legal_analyzer import LegalAnalyzer
from owasp_scanner import OWASPScanner
from pdf_report import PDFReportGenerator
from predictor import RiskPredictor
from professional_report import ProfessionalReport
from prompt_engine import PromptEngine
from rag_engine import EnrichedContext
from ranker import SmartRanker
from report import ReportGenerator
from reviewer import CodeReviewer
from rule_chain import RuleChainEngine
from smart_risk import SmartRiskModel
from validator import RefactoringValidator
from xref import CrossReference


class ServiceRegistry:
    """Singleton manager for all analysis services."""

    def __init__(self) -> None:
        self._bug_scanner: Optional[BugScanner] = None
        self._reviewer: Optional[CodeReviewer] = None
        self._dashboard: Optional[HealthDashboard] = None
        self._predictor: Optional[RiskPredictor] = None
        self._insights: Optional[Insights] = None
        self._trend_analyzer: Optional[TrendAnalyzer] = None
        self._git_analytics: Optional[GitAnalytics] = None
        self._owasp_scanner: Optional[OWASPScanner] = None
        self._clone_detector: Optional[CloneDetector] = None
        self._feature_analyzer: Optional[FeatureAnalyzer] = None
        self._xref: Optional[CrossReference] = None
        self._analyzer_ctx: Optional[AnalyzerContext] = None
        self._rule_chain: Optional[RuleChainEngine] = None
        self._smart_risk: Optional[SmartRiskModel] = None
        self._benchmark: Optional[BenchmarkRunner] = None
        self._prompt_engine: Optional[PromptEngine] = None
        self._ranker: Optional[SmartRanker] = None
        self._validator: Optional[RefactoringValidator] = None
        self._enriched_context: Optional[EnrichedContext] = None
        self._report_generator: Optional[ReportGenerator] = None
        self._pdf_report_generator: Optional[PDFReportGenerator] = None
        self._professional_report: Optional[ProfessionalReport] = None
        self._legal_analyzer: Optional[LegalAnalyzer] = None

    @property
    def bug_scanner(self) -> BugScanner:
        """Lazy-loaded bug scanner service."""
        if self._bug_scanner is None:
            self._bug_scanner = BugScanner()
            self._bug_scanner.load()
        return self._bug_scanner

    @property
    def reviewer(self) -> CodeReviewer:
        """Lazy-loaded code reviewer service."""
        if self._reviewer is None:
            self._reviewer = CodeReviewer()
            self._reviewer.load()
        return self._reviewer

    @property
    def dashboard(self) -> HealthDashboard:
        """Lazy-loaded health dashboard service."""
        if self._dashboard is None:
            self._dashboard = HealthDashboard()
            self._dashboard.load()
        return self._dashboard

    @property
    def predictor(self) -> RiskPredictor:
        """Lazy-loaded risk predictor service."""
        if self._predictor is None:
            self._predictor = RiskPredictor()
            self._predictor.load()
        return self._predictor

    @property
    def insights(self) -> Insights:
        """Lazy-loaded code insights service."""
        if self._insights is None:
            self._insights = Insights()
            self._insights.load()
        return self._insights

    @property
    def trend_analyzer(self) -> TrendAnalyzer:
        """Lazy-loaded trend analyzer service."""
        if self._trend_analyzer is None:
            self._trend_analyzer = TrendAnalyzer()
            self._trend_analyzer.load()
        return self._trend_analyzer

    @property
    def git_analytics(self) -> GitAnalytics:
        """Lazy-loaded git analytics service."""
        if self._git_analytics is None:
            self._git_analytics = GitAnalytics()
        return self._git_analytics

    @property
    def owasp_scanner(self) -> OWASPScanner:
        """Lazy-loaded OWASP vulnerability scanner service."""
        if self._owasp_scanner is None:
            self._owasp_scanner = OWASPScanner()
        return self._owasp_scanner

    @property
    def clone_detector(self) -> CloneDetector:
        """Lazy-loaded code clone detector service."""
        if self._clone_detector is None:
            self._clone_detector = CloneDetector()
            self._clone_detector.load()
        return self._clone_detector

    @property
    def feature_analyzer(self) -> FeatureAnalyzer:
        """Lazy-loaded feature analyzer service."""
        if self._feature_analyzer is None:
            self._feature_analyzer = FeatureAnalyzer()
            self._feature_analyzer.load()
        return self._feature_analyzer

    @property
    def xref(self) -> CrossReference:
        """Lazy-loaded cross-reference service."""
        if self._xref is None:
            self._xref = CrossReference()
            self._xref.load()
        return self._xref

    @property
    def analyzer_ctx(self) -> AnalyzerContext:
        """Lazy-loaded analyzer context service."""
        if self._analyzer_ctx is None:
            self._analyzer_ctx = AnalyzerContext()
            self._analyzer_ctx.load()
        return self._analyzer_ctx

    @property
    def rule_chain(self) -> RuleChainEngine:
        """Lazy-loaded rule chain engine service."""
        if self._rule_chain is None:
            self._rule_chain = RuleChainEngine()
        return self._rule_chain

    @property
    def smart_risk(self) -> SmartRiskModel:
        """Lazy-loaded smart risk model service."""
        if self._smart_risk is None:
            self._smart_risk = SmartRiskModel()
            self._smart_risk.load_history()
        return self._smart_risk

    @property
    def benchmark(self) -> BenchmarkRunner:
        """Lazy-loaded benchmark runner service."""
        if self._benchmark is None:
            self._benchmark = BenchmarkRunner()
        return self._benchmark

    @property
    def prompt_engine(self) -> PromptEngine:
        """Lazy-loaded prompt engine service."""
        if self._prompt_engine is None:
            self._prompt_engine = PromptEngine()
        return self._prompt_engine

    @property
    def ranker(self) -> SmartRanker:
        """Lazy-loaded smart ranker service."""
        if self._ranker is None:
            self._ranker = SmartRanker()
            self._ranker.load_feedback()
        return self._ranker

    @property
    def validator(self) -> RefactoringValidator:
        """Lazy-loaded refactoring validator service."""
        if self._validator is None:
            self._validator = RefactoringValidator()
        return self._validator

    @property
    def enriched_context(self) -> EnrichedContext:
        """Lazy-loaded enriched context service."""
        if self._enriched_context is None:
            self._enriched_context = EnrichedContext()
        return self._enriched_context

    @property
    def report_generator(self) -> ReportGenerator:
        """Lazy-loaded report generator service."""
        if self._report_generator is None:
            self._report_generator = ReportGenerator()
        return self._report_generator

    @property
    def pdf_report_generator(self) -> PDFReportGenerator:
        """Lazy-loaded PDF report generator service."""
        if self._pdf_report_generator is None:
            self._pdf_report_generator = PDFReportGenerator()
        return self._pdf_report_generator

    @property
    def professional_report(self) -> ProfessionalReport:
        """Lazy-loaded professional report service."""
        if self._professional_report is None:
            self._professional_report = ProfessionalReport()
        return self._professional_report

    @property
    def legal_analyzer(self) -> LegalAnalyzer:
        """Lazy-loaded legal analyzer service."""
        if self._legal_analyzer is None:
            self._legal_analyzer = LegalAnalyzer()
        return self._legal_analyzer

    def reset(self) -> None:
        """Tum servisleri temizle (testlerde kullanilir)."""
        self.__init__()  # type: ignore[misc]


_registry: Optional[ServiceRegistry] = None


def get_services() -> ServiceRegistry:
    """Global ServiceRegistry instance (singleton)."""
    global _registry
    if _registry is None:
        _registry = ServiceRegistry()
    return _registry
