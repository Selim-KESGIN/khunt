"""
Web Routes — Tum kod analiz fonksiyonlari icin web arayuzu.
"""

import json as _json
import logging
from pathlib import Path
from typing import Any, Dict

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

logger = logging.getLogger("web_routes")

from config import get_config
from jinja2 import Environment, FileSystemLoader
from services import get_services

web = APIRouter(prefix="/web")

_templates = Environment(
    loader=FileSystemLoader(str(Path(__file__).parent / "templates")),
    autoescape=True,
)
_templates.trim_blocks = True
_templates.lstrip_blocks = True


def _render(template_name: str, **context: Any) -> str:
    tmpl = _templates.get_template(template_name)
    context.setdefault("page", "dashboard")
    return tmpl.render(**context)


# ===== DATA HELPERS =====


def _svc():
    return get_services()


def _cfg():
    return get_config()


def _get_health() -> Dict[str, Any]:
    return _svc().dashboard.compute_score()


def _get_bugs() -> Dict[str, Any]:
    return _svc().bug_scanner.summary()


# ===== DASHBOARD =====


@web.get("/dashboard", response_class=HTMLResponse)
async def web_dashboard(request: Request) -> HTMLResponse:
    health = _svc().dashboard.compute_score()
    s = health.get("stats", {})
    c = health.get("components", {})
    b = health.get("bugs", {})
    html = _render(
        "dashboard.html",
        page="dashboard",
        overall_score=health.get("overall_score", 0),
        grade=health.get("grade", "?"),
        files=s.get("files", 0),
        functions=s.get("functions", 0),
        classes=s.get("classes", 0),
        avg_complexity=c.get("avg_complexity", 0),
        total_bugs=b.get("total_bugs", 0),
        anti_patterns=c.get("anti_patterns", 0),
        chart_dist=_json.dumps(
            {
                "labels": list(s.get("complexity_distribution", {}).keys()),
                "values": list(s.get("complexity_distribution", {}).values()),
                "colors": ["#3fb950", "#d2991d", "#db6d28", "#f85149"],
            }
        ),
        chart_bugs=_json.dumps(
            {
                "labels": list(b.get("by_severity", {}).keys()),
                "values": list(b.get("by_severity", {}).values()),
                "colors": ["#f85149", "#d2991d", "#58a6ff"],
            }
        ),
    )
    return HTMLResponse(html)


# ===== BUGS =====


@web.get("/bugs", response_class=HTMLResponse)
async def web_bugs(
    request: Request, severity: str = "", search: str = ""
) -> HTMLResponse:
    bugs_data = _svc().bug_scanner.summary()
    bugs = bugs_data.get("top_bugs", [])
    if severity:
        bugs = [b for b in bugs if b.get("severity") == severity]
    if search:
        q = search.lower()
        bugs = [
            b
            for b in bugs
            if q in b.get("message", "").lower()
            or q in b.get("location", "").lower()
            or q in b.get("cwe", "").lower()
        ]
    by_sev = {}
    for b in bugs:
        s = b.get("severity", "info")
        by_sev[s] = by_sev.get(s, 0) + 1
    html = _render(
        "bugs.html",
        page="bugs",
        total=len(bugs),
        by_severity=by_sev,
        top_bugs=bugs,
        severity=severity,
        search=search,
    )
    return HTMLResponse(html)


# ===== REVIEW =====


@web.get("/review", response_class=HTMLResponse)
async def web_review(request: Request, func: str = "") -> HTMLResponse:
    all_review = _svc().reviewer.review_all()
    sev = all_review.get("severity_breakdown", {})
    html = _render(
        "review.html",
        page="review",
        total_functions=all_review.get("total_functions", 0),
        total_issues=all_review.get("total_issues", 0),
        avg_func_score=all_review.get("avg_func_score", 0),
        error_count=sev.get("error", 0),
        warning_count=sev.get("warning", 0),
        info_count=sev.get("info", 0),
        worst_functions=all_review.get("worst_functions", []),
        best_functions=all_review.get("best_functions", []),
    )
    return HTMLResponse(html)


# ===== PREDICT =====


@web.get("/predict", response_class=HTMLResponse)
async def web_predict(request: Request, top_n: int = 30) -> HTMLResponse:
    rp = _svc().predictor
    sm = rp.summary(fast=True)
    risks_raw = rp.top_risks(top_n, fast=True)
    risks = [
        {
            "icon": {"critical": "🔴", "high": "🟡", "medium": "🟠", "low": "🟢"}.get(
                r.get("risk_level", ""), "•"
            ),
            "function": r.get("function", ""),
            "risk_score": r.get("risk_score", 0),
            "risk_level": r.get("risk_level", ""),
            "recommendation": r.get("recommendation", ""),
            "factors": r.get("critical_factors", []),
        }
        for r in risks_raw
    ]
    html = _render(
        "predict.html",
        page="predict",
        total=sm.get("total", 0),
        avg_score=sm.get("avg_score", 0),
        critical=sm.get("by_level", {}).get("critical", 0),
        high=sm.get("by_level", {}).get("high", 0),
        risks=risks,
    )
    return HTMLResponse(html)


# ===== TRENDS =====


@web.get("/trends", response_class=HTMLResponse)
async def web_trends(request: Request) -> HTMLResponse:
    br = _svc().benchmark
    trend = br.trend()
    history = br._load_history()
    html = _render(
        "trends.html",
        page="trends",
        samples=trend.get("samples", 0),
        delta=trend.get("delta", 0),
        delta_icon=(
            "📈"
            if trend.get("delta", 0) > 0
            else "📉" if trend.get("delta", 0) < 0 else "➡️"
        ),
        first_score=trend.get("first_score", 0),
        last_score=trend.get("last_score", 0),
        trend_text=trend.get("trend", "?"),
        first_date=trend.get("first_date", "?"),
        last_date=trend.get("last_date", "?"),
        labels=_json.dumps([h.get("timestamp", "")[:10] for h in history]),
        values=_json.dumps([h.get("scores", {}).get("overall", 0) for h in history]),
    )
    return HTMLResponse(html)


# ===== REPORTS =====


@web.get("/reports", response_class=HTMLResponse)
async def web_reports(request: Request) -> HTMLResponse:
    try:
        pr = _svc().professional_report
        data = pr._collect()
        health = data.get("health", {})
        bugs = data.get("bugs", {})
        stats = data.get("stats", {})
    except Exception:
        health, bugs, stats = {}, {}, {}
    try:
        from llm_client import LLMClient

        llm = LLMClient()
        sc_status = "✅ LLM aktif" if llm.is_available else "❌ LLM kullanilamaz"
    except Exception:
        sc_status = "❌ LLM kullanilamaz"
    html = _render(
        "reports.html",
        page="reports",
        score=health.get("overall_score", 0),
        grade=health.get("grade", "?"),
        files=stats.get("files", 0),
        functions=stats.get("functions", 0),
        total_bugs=bugs.get("total_bugs", 0),
        avg_cc=stats.get("avg_complexity", 0),
        sc_status=sc_status,
        audit={"total_events": 0},
    )
    return HTMLResponse(html)


@web.get("/reports/{report_type}", response_class=HTMLResponse)
async def web_report_page(
    request: Request, report_type: str, fmt: str = "html"
) -> HTMLResponse:
    pr = _svc().professional_report
    content = pr.render(report_type=report_type, fmt=fmt)
    if fmt == "markdown":
        return HTMLResponse(
            f"<pre style='background:var(--bg);padding:24px;font-size:13px;max-width:900px;margin:0 auto'>{content}</pre>"
        )
    return HTMLResponse(content)


# ===== LEGAL =====


@web.get("/legal", response_class=HTMLResponse)
async def web_legal(request: Request) -> HTMLResponse:
    analyzer = _svc().legal_analyzer
    findings, compliance = [], {}
    try:
        meta_path = Path(_cfg().index.metadata_path)
        if meta_path.exists():
            chunks = _json.loads(meta_path.read_text())
            text = "\n\n".join(ch.get("text", "") for ch in chunks[:200])
            findings = analyzer.analyze(text, "metadata")
            compliance = analyzer.analyze_mevzuat_compliance(text)
    except Exception:
        logger.debug("Non-critical error in web route", exc_info=True)
    plugins = []
    try:
        from domain_plugin import get_registry

        registry = get_registry()
        registry.discover(str(_cfg().project_root))
        plugins = [
            {
                "domain": p["domain"],
                "name": p["name"],
                "description": p["description"],
                "enabled": p["enabled"],
                "rules_count": p["rules_count"],
            }
            for p in registry.list_plugins()
        ]
    except Exception:
        logger.debug("Non-critical error in web route", exc_info=True)
    sev_counts: Dict[str, int] = {}
    for f in findings:
        sev_counts[f.get("severity", "info")] = (
            sev_counts.get(f.get("severity", "info"), 0) + 1
        )
    html = _render(
        "legal.html",
        page="legal",
        comp_score=compliance.get("compliance_score", 0),
        comp_grade=compliance.get("grade", "?"),
        comp_color=(
            "green"
            if compliance.get("compliance_score", 0) >= 90
            else (
                "yellow"
                if compliance.get("compliance_score", 0) >= 70
                else "orange" if compliance.get("compliance_score", 0) >= 50 else "red"
            )
        ),
        mevzuat_atif=compliance.get("mevzuat_atif", 0),
        court_references=compliance.get("court_references", 0),
        pii_issues=compliance.get("pii_issues", 0),
        pii_errors=compliance.get("pii_errors", 0),
        compliance_summary=compliance.get("summary", "Veri yok"),
        total_findings=len(findings),
        meta_target="Metadata",
        findings=findings[:30],
        error_count=sev_counts.get("error", 0),
        warning_count=sev_counts.get("warning", 0),
        info_count=sev_counts.get("info", 0),
        plugins=plugins,
    )
    return HTMLResponse(html)


# ===== PATTERNS =====


@web.get("/patterns", response_class=HTMLResponse)
async def web_patterns(request: Request) -> HTMLResponse:
    try:
        from patterns import PatternDetector

        pd = PatternDetector()
        pd.load()
        results = pd.detect()
        design = [
            r
            for r in results
            if "⚠️" not in r.get("pattern", "") and "🔴" not in r.get("pattern", "")
        ]
        anti = [
            r
            for r in results
            if "⚠️" in r.get("pattern", "") or "🔴" in r.get("pattern", "")
        ]
    except Exception:
        design, anti = [], []
    html = _render(
        "patterns.html",
        page="patterns",
        design_count=len(design),
        anti_count=len(anti),
        design_patterns=design,
        anti_patterns=anti,
    )
    return HTMLResponse(html)


# ===== REFACTOR =====


@web.get("/refactor", response_class=HTMLResponse)
async def web_refactor(
    request: Request, target: str = "all", severity: str = "", search: str = ""
) -> HTMLResponse:
    from refactor import RefactorEngine

    engine = RefactorEngine()
    engine.load()
    suggestions = engine.analyze_all() if target == "all" else engine.analyze(target)
    # Deduplicate by location+title
    seen = set()
    items = []
    for s in suggestions:
        key = (s.location, s.title)
        if key in seen:
            continue
        seen.add(key)
        items.append(
            {
                "title": s.title,
                "severity": s.severity,
                "location": s.location,
                "effort": s.effort,
                "explanation": s.explanation,
                "before": s.before[:400],
                "after": s.after[:400],
            }
        )
    if severity:
        items = [i for i in items if i["severity"] == severity]
    if search:
        q = search.lower()
        items = [
            i
            for i in items
            if q in i.get("title", "").lower()
            or q in i.get("location", "").lower()
            or q in i.get("explanation", "").lower()
        ]
    html = _render(
        "refactor.html",
        page="refactor",
        suggestions=items,
        count=len(items),
        severity=severity,
        search=search,
    )
    return HTMLResponse(html)


@web.post("/refactor/apply", response_class=HTMLResponse)
async def web_refactor_apply(request: Request) -> HTMLResponse:
    """Auto-apply validated refactoring suggestions."""
    from refactor import RefactorEngine
    from self_perfect import create_project_backup, replace_function_in_file
    from validator import RefactoringValidator

    engine = RefactorEngine()
    engine.load()
    suggestions = engine.analyze_all()
    validator = RefactoringValidator()
    backup_path = create_project_backup()

    applied, skipped, failed = 0, 0, 0
    results = []
    for s in suggestions[:50]:  # Process top 50 safely
        vresult = validator.validate(s.before, s.after)
        if vresult.get("pass_rate", 0) >= 75:
            try:
                import re

                fn_match = re.search(r"def\s+(\w+)\s*\(", s.before)
                if fn_match:
                    import json

                    with open("./data/code_metadata.json") as f:
                        meta = json.load(f)
                    target_file = None
                    for ch in meta:
                        if ch.get("function_name") == fn_match.group(1):
                            target_file = ch.get("file")
                            break
                    if target_file:
                        from pathlib import Path

                        source = Path(target_file).read_text()
                        new_source = replace_function_in_file(
                            source, fn_match.group(1), s.after
                        )
                        if new_source:
                            Path(target_file).write_text(new_source)
                            applied += 1
                            results.append(f"✅ {fn_match.group(1)} in {target_file}")
                            continue
                skipped += 1
            except Exception as e:
                failed += 1
                results.append(f"❌ {s.title}: {str(e)[:80]}")
        else:
            skipped += 1

    html = _render(
        "refactor_apply_result.html",
        page="refactor",
        applied=applied,
        skipped=skipped,
        failed=failed,
        backup=str(backup_path),
        results=results,
    )
    return HTMLResponse(html)


# ===== TESTGEN =====


@web.get("/testgen", response_class=HTMLResponse)
async def web_testgen(request: Request, target: str = "") -> HTMLResponse:
    tests = {}
    error = ""
    if target:
        try:
            from testgen import TestGenerator

            tg = TestGenerator()
            if not tg.load():
                error = "Metadata bulunamadi"
            elif target == "all":
                import tempfile

                with tempfile.TemporaryDirectory() as tmpdir:
                    saved = tg.generate_all(str(tmpdir))
                    for name in list(saved.keys())[:10]:
                        try:
                            with open(saved[name]) as f:
                                tests[name] = f.read()[:2000]
                        except Exception:
                            tests[name] = f"<dosya okunamadi: {saved[name]}>"
            else:
                code = tg.generate(target)
                if "not found" not in code:
                    tests[target] = code[:3000]
                else:
                    error = f"Fonksiyon bulunamadi: {target}"
        except Exception as e:
            error = str(e)[:200]
    html = _render(
        "testgen.html", page="testgen", target=target, tests=tests, error=error
    )
    return HTMLResponse(html)


# ===== ARCH =====


@web.get("/arch", response_class=HTMLResponse)
async def web_arch(request: Request) -> HTMLResponse:
    try:
        from architect import ArchitectureAnalyzer

        aa = ArchitectureAnalyzer()
        aa.load()
        ls = aa.layer_summary()
        layers = ls.get("layers", {})
        files_by_layer = ls.get("files_by_layer", {})
    except Exception:
        layers, files_by_layer = {}, {}
    html = _render(
        "arch.html", page="arch", layers=layers, files_by_layer=files_by_layer
    )
    return HTMLResponse(html)


# ===== STANDARDS =====


@web.get("/standards", response_class=HTMLResponse)
async def web_standards(
    request: Request, severity: str = "", search: str = ""
) -> HTMLResponse:
    from standards_checker import StandardsChecker

    checker = StandardsChecker()
    violations = checker.check_all()
    summary = checker.summary()
    items = [
        {
            "rule_id": v.rule_id,
            "rule_name": v.rule_name,
            "severity": v.severity,
            "file": v.file,
            "function": v.function,
            "line": v.line,
            "message": v.message,
            "suggestion": v.suggestion,
        }
        for v in violations
    ]
    if severity:
        items = [i for i in items if i["severity"] == severity]
    if search:
        q = search.lower()
        items = [
            i
            for i in items
            if q in i.get("message", "").lower()
            or q in i.get("file", "").lower()
            or q in i.get("rule_name", "").lower()
        ]
    html = _render(
        "standards.html",
        page="standards",
        score=summary.get("score", 0),
        grade=summary.get("grade", "?"),
        total=len(items),
        violations=items,
        severity=severity,
        search=search,
    )
    return HTMLResponse(html)


# ===== RESOURCE =====


@web.get("/resource", response_class=HTMLResponse)
async def web_resource(request: Request) -> HTMLResponse:
    ram = {}
    try:
        import psutil

        proc = psutil.Process()
        mem = proc.memory_info()
        ram = {
            "rss_mb": round(mem.rss / 1024 / 1024, 1),
            "vms_mb": round(mem.vms / 1024 / 1024, 1),
            "cpu": round(proc.cpu_percent(interval=0.1), 1),
            "threads": proc.num_threads(),
        }
    except Exception:
        logger.debug("Non-critical error in web route", exc_info=True)
    mem_prof = {}
    try:
        from indexer import CodeIndexer

        idx = CodeIndexer()
        mem_prof = idx.profile_memory()
    except Exception:
        logger.debug("Non-critical error in web route", exc_info=True)
    html = _render("resource.html", page="resource", ram=ram, memory=mem_prof)
    return HTMLResponse(html)


# ===== PERF =====


@web.get("/perf", response_class=HTMLResponse)
async def web_perf(request: Request) -> HTMLResponse:
    try:
        from perf_optimizer import get_cache

        cache = get_cache()
        stats = cache.stats()
    except Exception:
        stats = {}
    html = _render("perf.html", page="perf", cache_stats=stats)
    return HTMLResponse(html)


# ===== HISTORY =====


@web.get("/history", response_class=HTMLResponse)
async def web_history(request: Request) -> HTMLResponse:
    try:
        from query_history import QueryHistory

        hist = QueryHistory()
        recent = hist.recent(limit=30)
    except Exception:
        recent = []
    html = _render("history.html", page="history", entries=recent)
    return HTMLResponse(html)


# ===== INDEX =====


@web.get("/index", response_class=HTMLResponse)
async def web_index_page(request: Request) -> HTMLResponse:
    from rag_engine import RAGEngine

    engine = RAGEngine()
    try:
        has_index = engine.load_index()
        stats = engine.stats() if has_index else {}
    finally:
        engine.close()
    html = _render("index_page.html", page="index", index_loaded=has_index, stats=stats)
    return HTMLResponse(html)


# ===== ADVISOR =====


@web.get("/advisor", response_class=HTMLResponse)
async def web_advisor(request: Request) -> HTMLResponse:
    advice = ""
    critical_bugs = []
    try:
        from advisor import ProactiveAdvisor

        adv = ProactiveAdvisor()
        adv.load()
        advice = str(adv.briefing())[:8000]
        # Also get critical bugs for details
        bugs_data = _svc().bug_scanner.summary()
        critical_bugs = [
            b for b in bugs_data.get("top_bugs", []) if b.get("severity") == "error"
        ][:30]
    except Exception as e:
        advice = f"Advisor yuklenemedi: {e}"
    html = _render(
        "advisor.html", page="advisor", advice=advice, critical_bugs=critical_bugs
    )
    return HTMLResponse(html)


# ===== DOMAIN =====


@web.get("/domain", response_class=HTMLResponse)
async def web_domain(request: Request) -> HTMLResponse:
    plugins = []
    try:
        from domain_plugin import get_registry

        registry = get_registry()
        registry.discover(str(_cfg().project_root))
        plugins = registry.list_plugins()
    except Exception:
        logger.debug("Non-critical error in web route", exc_info=True)
    html = _render("domain.html", page="domain", plugins=plugins)
    return HTMLResponse(html)


# ===== CHART DATA API =====


@web.get("/api/charts/complexity")
async def chart_complexity() -> dict[str, Any]:
    health = _svc().dashboard.compute_score()
    dist = health.get("stats", {}).get("complexity_distribution", {})
    return {"labels": list(dist.keys()), "values": list(dist.values())}


@web.get("/api/charts/bugs")
async def chart_bugs() -> dict[str, Any]:
    bugs_data = _svc().bug_scanner.summary()
    by_sev = bugs_data.get("by_severity", {})
    return {"labels": list(by_sev.keys()), "values": list(by_sev.values())}


@web.get("/api/charts/score-history")
async def chart_history() -> dict[str, Any]:
    from benchmark import BenchmarkRunner

    br = BenchmarkRunner()
    history = br._load_history()
    return {
        "labels": [h.get("timestamp", "")[:10] for h in history],
        "values": [h.get("scores", {}).get("overall", 0) for h in history],
    }
