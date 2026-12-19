"""
Code-RAG Pro CLI — Command registry.

Tum CLI komutlarini tek bir yerden export eder.
cli_legacy.py'den ayrilmis moduler iciin kullanilir.
"""

from cli.commands.analysis import cmd_docs as cmd_autodoc
from cli.commands.analysis import cmd_fullscan
from cli.commands.analyze import cmd_analyze
from cli.commands.arch import cmd_arch
from cli.commands.ask import cmd_ask
from cli.commands.backup import cmd_backup
from cli.commands.benchmark import cmd_benchmark
from cli.commands.brief import cmd_brief
from cli.commands.bugs import cmd_bugs
from cli.commands.cfg import cmd_cfg
from cli.commands.chain import cmd_chain
from cli.commands.clones import cmd_clones
from cli.commands.dashboard import cmd_dashboard
from cli.commands.dataflow import cmd_dataflow
from cli.commands.docs import cmd_docs
from cli.commands.domain import cmd_domain
from cli.commands.enrich import cmd_enrich
from cli.commands.features import cmd_features
from cli.commands.files import cmd_files
from cli.commands.git import cmd_git
from cli.commands.graph import cmd_graph
from cli.commands.history import cmd_history
from cli.commands.impact import cmd_impact
from cli.commands.index import cmd_index
from cli.commands.insights import cmd_insights
from cli.commands.interpret import cmd_interpret
from cli.commands.legal import cmd_legal
from cli.commands.like import cmd_like
from cli.commands.lint import cmd_lint
from cli.commands.owasp import cmd_owasp
from cli.commands.patterns import cmd_patterns
from cli.commands.pdfreport import cmd_pdfreport
from cli.commands.perf import cmd_perf
from cli.commands.predict import cmd_predict
from cli.commands.profiles import cmd_profiles
from cli.commands.projects import cmd_projects
from cli.commands.prompts import cmd_prompts
from cli.commands.proreport import cmd_proreport
from cli.commands.quickscan import cmd_quickscan
from cli.commands.refactor import cmd_refactor
from cli.commands.repl import cmd_repl
from cli.commands.report import cmd_report
from cli.commands.resource import cmd_resource
from cli.commands.review import cmd_review
from cli.commands.rules import cmd_rules
from cli.commands.search import cmd_search
from cli.commands.selfperfect import cmd_selfperfect
from cli.commands.serve import cmd_serve
from cli.commands.smartrisk import cmd_smartrisk
from cli.commands.special import cmd_advisor, cmd_architect, cmd_depgraph
from cli.commands.special import cmd_self_consistency as cmd_selfconsistency
from cli.commands.standards import cmd_standards
from cli.commands.stats import cmd_stats
from cli.commands.status import cmd_status
from cli.commands.testgen import cmd_testgen
from cli.commands.tools import cmd_bugscan
from cli.commands.trend import cmd_trend
from cli.commands.validate import cmd_validate
from cli.commands.watch import cmd_watch
from cli.commands.xref import cmd_xref

COMMAND_HANDLERS = {
    "index": cmd_index,
    "search": cmd_search,
    "ask": cmd_ask,
    "files": cmd_files,
    "stats": cmd_stats,
    "status": cmd_status,
    "history": cmd_history,
    "xref": cmd_xref,
    "graph": cmd_graph,
    "insights": cmd_insights,
    "profiles": cmd_profiles,
    "review": cmd_review,
    "impact": cmd_impact,
    "docs": cmd_docs,
    "git": cmd_git,
    "patterns": cmd_patterns,
    "refactor": cmd_refactor,
    "bugs": cmd_bugs,
    "bug-scan": cmd_bugscan,
    "predict": cmd_predict,
    "dashboard": cmd_dashboard,
    "testgen": cmd_testgen,
    "arch": cmd_arch,
    "architect": cmd_architect,
    "brief": cmd_brief,
    "advisor": cmd_advisor,
    "autodoc": cmd_autodoc,
    "depgraph": cmd_depgraph,
    "like": cmd_like,
    "report": cmd_report,
    "backup": cmd_backup,
    "analyze": cmd_analyze,
    "chain": cmd_chain,
    "smart-risk": cmd_smartrisk,
    "standards": cmd_standards,
    "self-perfect": cmd_selfperfect,
    "interpret": cmd_interpret,
    "serve": cmd_serve,
    "watch": cmd_watch,
    "clones": cmd_clones,
    "dataflow": cmd_dataflow,
    "cfg": cmd_cfg,
    "rules": cmd_rules,
    "owasp": cmd_owasp,
    "resource": cmd_resource,
    "projects": cmd_projects,
    "benchmark": cmd_benchmark,
    "perf": cmd_perf,
    "prompts": cmd_prompts,
    "feature": cmd_features,
    "features": cmd_features,
    "enrich": cmd_enrich,
    "trend": cmd_trend,
    "validate": cmd_validate,
    "full-scan": cmd_fullscan,
    "pdf-report": cmd_pdfreport,
    "quick-scan": cmd_quickscan,
    "self-consistency": cmd_selfconsistency,
    "pro-report": cmd_proreport,
    "domain": cmd_domain,
    "legal": cmd_legal,
    "lint": cmd_lint,
    "repl": cmd_repl,
}
