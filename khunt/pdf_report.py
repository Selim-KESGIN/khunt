"""
PDF Report Generator — Professional project analysis reports.
Uses reportlab for clean, consistent PDF output.

Usage:
    gen = PDFReportGenerator()
    gen.collect()
    gen.save("report.pdf")

Author: Selim Keskin
"""

import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        Flowable,
        HRFlowable,
        PageBreak,
        Paragraph,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
    )

    logger = logging.getLogger(__name__)

    # ── Color palette (dark theme) ──
    C_BG = colors.HexColor("#0d1117")
    C_PANEL = colors.HexColor("#161b22")
    C_BORDER = colors.HexColor("#30363d")
    C_TEXT = colors.HexColor("#c9d1d9")
    C_DIM = colors.HexColor("#8b949e")
    C_CYAN = colors.HexColor("#58a6ff")
    C_GREEN = colors.HexColor("#3fb950")
    C_YELLOW = colors.HexColor("#d2991d")
    C_RED = colors.HexColor("#f85149")
    C_ORANGE = colors.HexColor("#db6d28")
    C_WHITE = colors.white

    GRADE_COLORS = {"A": C_GREEN, "B": C_YELLOW, "C": C_ORANGE, "D": C_RED, "F": C_RED}
    SEV_COLORS = {"error": C_RED, "warning": C_YELLOW, "info": C_CYAN}
    REPORTLAB_AVAILABLE = True
except ImportError:  # reportlab is an optional dependency (pdf extra)
    REPORTLAB_AVAILABLE = False
    colors = None
    (
        C_BG,
        C_PANEL,
        C_BORDER,
        C_TEXT,
        C_DIM,
        C_CYAN,
        C_GREEN,
        C_YELLOW,
        C_RED,
        C_ORANGE,
        C_WHITE,
    ) = (None,) * 11
    GRADE_COLORS: dict = {}  # type: ignore[no-redef]
    SEV_COLORS: dict = {}  # type: ignore[no-redef]
    # annotations are evaluated at def time — keep the names resolvable
    HRFlowable = TableStyle = Table = Paragraph = Spacer = Any
    PageBreak = SimpleDocTemplate = Flowable = Any

# ── Styles (created once, reused) ──
_STYLES = None


def _styles() -> Any:
    global _STYLES
    if _STYLES is None:
        s = getSampleStyleSheet()
        s.add(
            ParagraphStyle(
                "CoverTitle",
                fontSize=26,
                textColor=C_CYAN,
                alignment=TA_CENTER,
                spaceAfter=8,
            )
        )
        s.add(
            ParagraphStyle(
                "CoverSub",
                fontSize=12,
                textColor=C_DIM,
                alignment=TA_CENTER,
                spaceAfter=4,
            )
        )
        s.add(ParagraphStyle("SectionH1", fontSize=18, textColor=C_CYAN, spaceBefore=24, spaceAfter=8))
        s.add(ParagraphStyle("SectionH2", fontSize=13, textColor=C_TEXT, spaceBefore=14, spaceAfter=6))
        s.add(ParagraphStyle("Body", fontSize=9, textColor=C_TEXT, spaceAfter=3, leading=13))
        s.add(ParagraphStyle("BodyDim", fontSize=8, textColor=C_DIM, spaceAfter=2))
        s.add(ParagraphStyle("ScoreBig", fontSize=44, alignment=TA_CENTER, spaceAfter=4))
        s.add(ParagraphStyle("TableCell", fontSize=8, textColor=C_TEXT, leading=10))
        s.add(ParagraphStyle("TableHeader", fontSize=8, textColor=C_DIM, fontName="Helvetica-Bold"))
        _STYLES = s
    return _STYLES


def _hr() -> HRFlowable:
    return HRFlowable(width="100%", thickness=0.5, color=C_BORDER, spaceAfter=8)


def _table_style(header_bg: Any = C_PANEL) -> TableStyle:
    alt1 = colors.HexColor("#0d1117")
    alt2 = colors.HexColor("#161b22")
    return TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), header_bg),
            ("TEXTCOLOR", (0, 0), (-1, 0), C_DIM),
            ("TEXTCOLOR", (0, 1), (-1, -1), C_TEXT),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, C_BORDER),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [alt1, alt2]),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ]
    )


class PDFReportGenerator:
    """Professional PDF report generator."""

    def __init__(self) -> None:
        if not REPORTLAB_AVAILABLE:
            raise ImportError("reportlab is not installed: pip install reportlab")
        self._data: Dict[str, Any] = {}
        self._collected = False

    def collect(self) -> "PDFReportGenerator":
        self._data["generated_at"] = datetime.now(timezone.utc).isoformat()
        self._safe_collect("dashboard", self._collect_dashboard)
        self._safe_collect("bugs", self._collect_bugs)
        self._safe_collect("review", self._collect_review)
        self._safe_collect("standards", self._collect_standards)
        self._safe_collect("owasp", self._collect_owasp)
        self._collected = True
        return self

    def _safe_collect(self, key: str, fn: Callable[[], Any]) -> None:
        try:
            self._data[key] = fn()
        except Exception as e:
            self._data[key] = {"error": str(e)}

    def _collect_dashboard(self) -> Dict[str, Any]:
        from dashboard import HealthDashboard

        d = HealthDashboard()
        d.load()
        return d.compute_score()

    def _collect_bugs(self) -> Dict[str, Any]:
        from bug_scanner import BugScanner

        b = BugScanner()
        return b.summary() if b.load() else {}

    def _collect_review(self) -> Dict[str, Any]:
        from reviewer import CodeReviewer

        r = CodeReviewer()
        return r.review_all() if r.load() else {}

    def _collect_standards(self) -> Dict[str, Any]:
        from standards_checker import StandardsChecker

        s = StandardsChecker()
        v = s.check_all()
        return {
            "total": len(v),
            "score": s.score(),
            "by_sev": {k: len(x) for k, x in s.violations_by_severity().items()},
        }

    def _collect_owasp(self) -> List[Any]:
        from bug_scanner import BugScanner as BS
        from owasp_scanner import OWASPScanner

        bs = BS()
        if bs.load():
            return OWASPScanner().scan(bs.scan())
        return []

    # ── Build ──

    def build(self, path: str) -> str:
        if not self._collected:
            self.collect()

        S = _styles()
        doc = SimpleDocTemplate(
            str(path),
            pagesize=A4,
            leftMargin=18 * mm,
            rightMargin=18 * mm,
            topMargin=14 * mm,
            bottomMargin=14 * mm,
            title="Code-RAG Pro Report",
            author="Code-RAG Pro",
        )
        story: List[Flowable] = []

        # ── Cover ──
        d = self._data.get("dashboard", {})
        sc = d.get("overall_score", 0)
        gr = d.get("grade", "?")
        story.append(Spacer(1, 60))
        story.append(Paragraph("CODE-RAG PRO", S["CoverTitle"]))
        story.append(Paragraph("Project Analysis Report", S["CoverSub"]))
        story.append(Spacer(1, 24))
        sc_style = ParagraphStyle("tmp", parent=S["ScoreBig"], textColor=GRADE_COLORS.get(gr, C_DIM))
        story.append(Paragraph(f"{sc:.0f}/100", sc_style))
        story.append(Paragraph(f"Grade {gr}", S["CoverSub"]))
        story.append(Spacer(1, 16))
        story.append(Paragraph(datetime.now().strftime("%d %B %Y  %H:%M UTC"), S["CoverSub"]))
        story.append(PageBreak())

        # ── Executive Summary ──
        story.append(Paragraph("Executive Summary", S["SectionH1"]))
        story.append(_hr())
        s = d.get("stats", {})
        c = d.get("components", {})
        b = self._data.get("bugs", {})
        r = self._data.get("review", {})

        summary_items = [
            f"<b>Health Score:</b> {sc:.0f}/100 (Grade {gr})",
            f"<b>Files:</b> {s.get('files', 0)} | <b>Functions:</b> {s.get('functions', 0)}"
            f" | <b>Classes:</b> {s.get('classes', 0)}",
            f"<b>Total Lines:</b> {s.get('total_lines', 0):,}"
            f" | <b>Avg Complexity:</b> {c.get('avg_complexity', 0):.1f}",
            f"<b>Bugs Found:</b> {b.get('total_bugs', 0)}"
            f" (error: {b.get('by_severity', {}).get('error', 0)}"
            f", warning: {b.get('by_severity', {}).get('warning', 0)})",
            f"<b>Code Quality:</b> {c.get('code_quality', 0):.1f}/100"
            f" | <b>Anti-Patterns:</b> {c.get('anti_patterns', 0)}",
        ]
        for item in summary_items:
            story.append(Paragraph(f"• {item}", S["Body"]))
        story.append(Spacer(1, 10))

        # ── Key Metrics ──
        story.append(Paragraph("Key Metrics", S["SectionH1"]))
        story.append(_hr())
        metrics = [
            ("Files", str(s.get("files", 0))),
            ("Functions", str(s.get("functions", 0))),
            ("Classes", str(s.get("classes", 0))),
            ("Total Lines", f"{s.get('total_lines', 0):,}"),
            ("Avg Complexity", f"{c.get('avg_complexity', 0):.1f}"),
            ("Bugs", str(b.get("total_bugs", 0))),
            ("Code Quality", f"{c.get('code_quality', 0):.1f}/100"),
            ("Anti-Patterns", str(c.get("anti_patterns", 0))),
        ]
        t = _kpi_table(metrics, S)
        story.append(t)
        story.append(Spacer(1, 8))

        # ── Complexity ──
        dist = s.get("complexity_distribution", {})
        if dist:
            story.append(Paragraph("Complexity Distribution", S["SectionH2"]))
            colors_bar = [C_GREEN, C_YELLOW, C_ORANGE, C_RED]
            for i, (label, val) in enumerate(dist.items()):
                pct = val / max(dist.values(), default=1)
                bar = "█" * int(pct * 40)
                color = colors_bar[i] if i < len(colors_bar) else C_DIM
                _cname = color.hexval() if hasattr(color, "hexval") else "#8b949e"  # noqa: F841
                story.append(
                    Paragraph(
                        f'<font size="8">{label}: </font>'
                        f'<font size="8" color="{color.hexval()}">{bar}</font>'
                        f'<font size="8"> {val}</font>',
                        S["BodyDim"],
                    )
                )

        story.append(PageBreak())

        # ── Bug Analysis ──
        story.append(Paragraph("Bug Analysis", S["SectionH1"]))
        story.append(_hr())
        bugs_top = b.get("top_bugs", [])[:15]
        if bugs_top:
            bug_rows = [["Severity", "Rule/CWE", "Location", "Description"]]
            for bug in bugs_top:
                bug_rows.append(
                    [
                        bug.get("severity", "?").upper(),
                        bug.get("rule", bug.get("cwe", "?"))[:30],
                        f"{bug.get('file', '?')}:{bug.get('line', '?')}",
                        (bug.get("message", "") or "")[:70],
                    ]
                )
            t = Table(bug_rows, colWidths=[44, 64, 90, 290])
            t.setStyle(_table_style())
            story.append(t)
        else:
            story.append(Paragraph("No bugs found.", S["BodyDim"]))

        story.append(PageBreak())

        # ── Code Review ──
        story.append(Paragraph("Code Review", S["SectionH1"]))
        story.append(_hr())
        if r:
            story.append(
                Paragraph(
                    f"Functions: {r.get('total_functions', 0)} | "
                    f"Avg Score: {r.get('avg_func_score', 0):.1f}/100 | "
                    f"Issues: {r.get('total_issues', 0)}",
                    S["BodyDim"],
                )
            )
            story.append(Spacer(1, 6))

            worst = r.get("worst_functions", [])[:8]
            best = r.get("best_functions", [])[:5]

            story.append(Paragraph("Worst Functions", S["SectionH2"]))
            wf = [["Function", "Score"]]
            for w in worst:
                wf.append([w.get("name", "?"), str(w.get("score", 0))])
            t = Table(wf, colWidths=[320, 70])
            t.setStyle(_table_style())
            story.append(t)

            if best:
                story.append(Spacer(1, 10))
                story.append(Paragraph("Best Functions", S["SectionH2"]))
                bf = [["Function", "Score"]]
                for x in best:
                    bf.append([x.get("name", "?"), str(x.get("score", 0))])
                t2 = Table(bf, colWidths=[320, 70])
                t2.setStyle(_table_style())
                story.append(t2)
        story.append(PageBreak())

        # ── Standards ──
        std = self._data.get("standards", {})
        story.append(Paragraph("Standards Compliance", S["SectionH1"]))
        story.append(_hr())
        story.append(
            Paragraph(
                f"Score: {std.get('score', 0)}/100 | Violations: {std.get('total', 0)}",
                S["Body"],
            )
        )
        bys = std.get("by_sev", {})
        for sev in ["FAIL", "error", "WARN", "warning", "INFO", "info"]:
            if sev in bys and bys[sev] > 0:
                icon = "🔴" if sev in ("FAIL", "error") else "🟡" if sev in ("WARN", "warning") else "ℹ️"
                story.append(Paragraph(f"{icon} {sev}: {bys[sev]}", S["BodyDim"]))

        # ── OWASP ──
        ow = self._data.get("owasp", [])
        if isinstance(ow, list) and ow:
            story.append(Spacer(1, 12))
            story.append(Paragraph("OWASP Security", S["SectionH1"]))
            story.append(_hr())
            story.append(Paragraph(f"Classified bugs: {len(ow)}", S["BodyDim"]))
            rows = [["Category", "CVSS", "Description"]]
            for item in ow[:10]:
                rows.append(
                    [
                        item.get("owasp_category", "?"),
                        str(item.get("cvss_score", "?")),
                        (item.get("message", "") or "")[:70],
                    ]
                )
            t = Table(rows, colWidths=[140, 50, 300])
            t.setStyle(_table_style())
            story.append(t)

        # ── Footer ──
        story.append(Spacer(1, 20))
        story.append(_hr())
        story.append(
            Paragraph(
                f"Generated by Code-RAG Pro — {self._data.get('generated_at', '')[:19]}",
                S["BodyDim"],
            )
        )

        doc.build(story)
        return str(path)

    def save(self, path: str) -> str:
        return self.build(path)

    def to_bytes(self) -> bytes:
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            tmp = f.name
        try:
            self.build(tmp)
            return Path(tmp).read_bytes()
        finally:
            Path(tmp).unlink(missing_ok=True)


def _kpi_table(items: List[Any], S: Any) -> Table:
    """Render KPI grid table."""
    cols = 4
    rows = (len(items) + cols - 1) // cols
    data = []
    for r in range(rows):
        row = []
        for c in range(cols):
            i = r * cols + c
            if i < len(items):
                label, value = items[i]
                row.append(
                    Paragraph(
                        f'<font size="16" color="#58a6ff"><b>{value}</b></font><br/>'
                        f'<font size="7" color="#8b949e">{label}</font>',
                        S["TableCell"],
                    )
                )
            else:
                row.append(Paragraph("", S["TableCell"]))
        data.append(row)

    t = Table(data, colWidths=[120] * cols, rowHeights=[44] * rows)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), C_PANEL),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("GRID", (0, 0), (-1, -1), 0.5, C_BORDER),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return t


def generate_pdf(output_path: str = "./report.pdf") -> str:
    gen = PDFReportGenerator()
    gen.collect()
    return gen.save(output_path)
