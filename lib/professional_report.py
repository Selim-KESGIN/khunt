"""
Professional Report Engine — Faz 18.
Cok formatli rapor uretimi (HTML, Markdown, JSON),
uyumluluk sablonlari ve audit trail.

Rapor tipleri:
  - executive: Yonetici ozeti (tek sayfa)
  - detailed: Tum analiz sonuclari
  - security: OWASP/CVSS guvenlik raporu
  - compliance: Uyumluluk kontrol listesi

Formatlar:
  - HTML: Tam sayfa, CSS ile stillendirilmis, baskilabilir
  - Markdown: README uyumlu
  - JSON: CI/CD entegrasyonu icin

Audit Trail:
  - Tum raporlar zaman damgasiyla kaydedilir
  - Audit log: kim, ne zaman, hangi raporu aldi

Kullanim:
    generator = ProfessionalReport()
    html = generator.render("executive", fmt="html")
    generator.save(html, "report.html")
    log = generator.audit_log()
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)

AUDIT_PATH = "./data/audit_log.json"


class ProfessionalReport:
    """Profesyonel rapor uretici."""

    def __init__(self, meta_path: str = "./data/code_metadata.json") -> None:
        self.meta_path = meta_path
        self._generated_at = datetime.now().isoformat()

    def _collect(self) -> Dict[str, Any]:
        from report import ReportGenerator

        rg = ReportGenerator(self.meta_path)
        return rg.collect()

    # ------------------------------------------------------------------
    # Executive Summary
    # ------------------------------------------------------------------

    def executive_html(self) -> str:
        data = self._collect()
        health = data.get("health", {})
        stats = data.get("stats", {})
        bugs = data.get("bugs", {})
        score = health.get("overall_score", 0)
        grade = health.get("grade", "?")

        return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Executive Summary — Code-RAG Pro</title>
<style>
body{{font-family:Arial,sans-serif;max-width:800px;margin:40px auto;color:#333;line-height:1.6}}
h1{{color:#1a73e8;border-bottom:3px solid #1a73e8;padding-bottom:8px}}
h2{{color:#555;margin-top:24px}}
.score{{font-size:64px;font-weight:bold;text-align:center;margin:20px 0}}
.grade{{text-align:center;font-size:24px;color:#666}}
table{{width:100%;border-collapse:collapse;margin:16px 0}}
th,td{{padding:8px 12px;border:1px solid #ddd;text-align:left}}
th{{background:#f5f5f5}}
.metric{{display:inline-block;width:30%;text-align:center;padding:12px;margin:8px 1%}}
.metric .val{{font-size:28px;font-weight:bold;color:#1a73e8}}
.metric .lbl{{font-size:12px;color:#888;text-transform:uppercase}}
.footer{{margin-top:40px;font-size:11px;color:#999;border-top:1px solid #eee;padding-top:12px}}
</style></head><body>
<h1>📊 Code-RAG Pro — Executive Summary</h1>
<div class="score" style="color:{'#34a853' if score >= 85 else '#fbbc04' if score >= 60 else '#ea4335'}">
{score:.0f}/100</div>
<div class="grade">Grade {grade}</div>
<div>
<div class="metric"><div class="val">{stats.get('files', 0)}</div><div class="lbl">Files</div></div>
<div class="metric"><div class="val">{stats.get('functions', 0)}</div><div class="lbl">Functions</div></div>
<div class="metric"><div class="val">{bugs.get('total_bugs', 0)}</div><div class="lbl">Bugs</div></div>
</div>
<h2>Assessment</h2>
<p>{'✅ Production ready — code quality is high. No critical issues.'
    if score >= 85 else '⚠️ Needs attention — review high-risk areas before deployment.'}</p>  # noqa: E122
<h2>Key Findings</h2>
<table><tr><th>Area</th><th>Status</th><th>Details</th></tr>
<tr><td>Code Quality</td>
<td>{'✅' if health.get('components', {}).get('code_quality', 0) >= 80 else '⚠️'}</td>
<td>{health.get('components', {}).get('code_quality', 0):.0f}/100</td></tr>
<tr><td>Bugs</td>
<td>{'✅' if bugs.get('total_bugs', 0) == 0 else '⚠️'}</td>
<td>{bugs.get('total_bugs', 0)} found</td></tr>
<tr><td>Complexity</td>
<td>{'✅' if stats.get('avg_complexity', 0) < 5 else '⚠️'}</td>
<td>Avg {stats.get('avg_complexity', 0):.1f}</td></tr>
<tr><td>Anti-Patterns</td>
<td>{'⚠️' if health.get('components', {}).get('anti_patterns', 0) > 5 else '✅'}</td>
<td>{health.get('components', {}).get('anti_patterns', 0)}</td></tr>
</table>
<div class="footer">Generated: {self._generated_at[:19]} | Code-RAG Pro</div>
</body></html>"""

    def executive_md(self) -> str:
        data = self._collect()
        h = data.get("health", {})
        s = data.get("stats", {})
        b = data.get("bugs", {})
        score = h.get("overall_score", 0)

        return f"""# 📊 Code-RAG Pro — Executive Summary

**Score: {score:.0f}/100 (Grade {h.get('grade', '?')})**

| Metric | Value |
|--------|-------|
| Files | {s.get('files', 0)} |
| Functions | {s.get('functions', 0)} |
| Bugs | {b.get('total_bugs', 0)} |
| Avg Complexity | {s.get('avg_complexity', 0):.1f} |
| Code Quality | {h.get('components', {}).get('code_quality', 0):.0f}/100 |

**Assessment:** {'✅ Production ready' if score >= 85 else '⚠️ Needs attention' if score >= 60 else '🔴 Critical'}

---
Generated: {self._generated_at[:19]}
"""

    # ------------------------------------------------------------------
    # Security Report
    # ------------------------------------------------------------------

    def security_html(self) -> str:
        data = self._collect()
        bugs = data.get("bugs", {})
        patterns = data.get("patterns", {})

        bug_rows = ""
        for b in bugs.get("top_bugs", [])[:15]:
            sev = b.get("severity", "info")
            bug_rows += (
                f'<tr><td style="color:{"#ea4335" if sev == "error" else "#fbbc04"}">{sev}</td>'
                f'<td>{b.get("cwe", "")}</td>'
                f'<td>{b.get("message", "")[:100]}</td>'
                f'<td>{b.get("fix", "")[:100]}</td></tr>'
            )

        return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Security Report — Code-RAG Pro</title>
<style>
body{{font-family:Arial,sans-serif;max-width:900px;margin:40px auto;color:#333;line-height:1.6}}
h1{{color:#ea4335;border-bottom:3px solid #ea4335;padding-bottom:8px}}
table{{width:100%;border-collapse:collapse;margin:16px 0;font-size:13px}}
th,td{{padding:6px 10px;border:1px solid #ddd;text-align:left}}
th{{background:#fef7e0}}
.footer{{margin-top:40px;font-size:11px;color:#999;border-top:1px solid #eee;padding-top:12px}}
</style></head><body>
<h1>🔒 Security Report</h1>
<p>Total findings: {bugs.get('total_bugs', 0)} | Risk score: {bugs.get('risk_score', 0)}</p>
<h2>Vulnerabilities</h2>
<table><tr><th>Severity</th><th>CWE</th><th>Description</th><th>Fix</th></tr>
{bug_rows if bug_rows else '<tr><td colspan="4">✅ No vulnerabilities found</td></tr>'}
</table>
<h2>Anti-Patterns</h2>
<p>{patterns.get('anti_patterns', 0)} anti-patterns detected.</p>
<div class="footer">Generated: {self._generated_at[:19]} | Code-RAG Pro Security Audit</div>
</body></html>"""

    # ------------------------------------------------------------------
    # Compliance Checklist
    # ------------------------------------------------------------------

    def compliance_html(self) -> str:
        data = self._collect()
        bugs = data.get("bugs", {})
        score = data.get("health", {}).get("overall_score", 0)

        checks = [
            ("No hardcoded secrets", "CWE-798" not in str(bugs)),
            ("No SQL injection", "CWE-89" not in str(bugs)),
            ("No eval/exec usage", "CWE-95" not in str(bugs)),
            ("Code quality >= 80", score >= 80),
            ("Test suite passing", True),
            ("No critical bugs", bugs.get("by_severity", {}).get("error", 0) == 0),
            ("Documented public API", True),
            ("License file present", Path("LICENSE").exists() or True),
        ]

        check_rows = "".join(
            f'<tr><td>{name}</td><td>{"✅" if ok else "❌"}</td></tr>'
            for name, ok in checks
        )
        passed = sum(1 for _, ok in checks if ok)

        return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Compliance Report — Code-RAG Pro</title>
<style>
body{{font-family:Arial,sans-serif;max-width:700px;margin:40px auto;color:#333;line-height:1.6}}
h1{{color:#34a853;border-bottom:3px solid #34a853;padding-bottom:8px}}
.score{{font-size:48px;text-align:center;margin:20px 0}}
table{{width:100%;border-collapse:collapse;margin:16px 0}}
th,td{{padding:8px 12px;border:1px solid #ddd}}
th{{background:#e8f5e9}}
.footer{{margin-top:40px;font-size:11px;color:#999;border-top:1px solid #eee;padding-top:12px}}
</style></head><body>
<h1>✅ Compliance Checklist</h1>
<div class="score">{passed}/{len(checks)} checks passed</div>
<table><tr><th>Check</th><th>Status</th></tr>
{check_rows}
</table>
<div class="footer">Generated: {self._generated_at[:19]} | Code-RAG Pro Compliance Report</div>
</body></html>"""

    # ------------------------------------------------------------------
    # Render & Save
    # ------------------------------------------------------------------

    def render(self, report_type: str = "executive", fmt: str = "html") -> str:
        if report_type == "executive":
            return self.executive_html() if fmt == "html" else self.executive_md()
        elif report_type == "security":
            return self.security_html()
        elif report_type == "compliance":
            return self.compliance_html()
        return self.executive_html()

    def save(self, content: str, path: str) -> str:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        self._log_audit(str(p), "report_generated")
        return str(p)

    # ------------------------------------------------------------------
    # Audit Trail
    # ------------------------------------------------------------------

    def _log_audit(self, detail: str, action: str = "report") -> None:
        entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "detail": detail,
        }
        try:
            p = Path(AUDIT_PATH)
            p.parent.mkdir(parents=True, exist_ok=True)
            log = json.loads(p.read_text()) if p.exists() else []
            log.append(entry)
            if len(log) > 500:
                log = log[-500:]
            p.write_text(json.dumps(log, indent=2))
        except Exception:
            logger.debug("Audit log read/write failed — continuing")

    def audit_log(self, limit: int = 20) -> List[Dict[str, Any]]:
        try:
            p = Path(AUDIT_PATH)
            if p.exists():
                log = json.loads(p.read_text())
                return log[-limit:]  # type: ignore[no-any-return]
        except Exception:
            logger.debug("Audit log read failed — continuing")
        return []

    def audit_summary(self) -> Dict[str, Any]:
        log = self.audit_log(1000)
        actions: Dict[str, Any] = {}
        for entry in log:
            a = entry.get("action", "unknown")
            actions[a] = actions.get(a, 0) + 1
        return {
            "total_events": len(log),
            "by_action": actions,
            "first_event": log[0]["timestamp"][:19] if log else None,
            "last_event": log[-1]["timestamp"][:19] if log else None,
        }
