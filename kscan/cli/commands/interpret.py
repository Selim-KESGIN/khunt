"""interpret — AI risk interpreter command."""

import argparse
import json as _json
from typing import Any, Dict

from ai_interpreter import AIRiskInterpreter
from bug_scanner import BugScanner
from dashboard import HealthDashboard
from output_formatter import OutputFormatter
from patterns import PatternDetector
from reviewer import CodeReviewer


def cmd_interpret(args: "argparse.Namespace") -> int:
    """AI risk yorumlayici — tum raporlari birlestirip yonetici ozeti uretir."""

    fmt = OutputFormatter()
    try:

        # Tum analizor raporlarini topla
        fmt.print_info("📊 Analizor raporlari toplaniyor...")

        reports: Dict[str, Any] = {}

        # Dashboard / health
        try:
            dash = HealthDashboard()
            dash.load()
            reports["dashboard"] = dash.compute_score()
        except Exception as e:
            reports["dashboard"] = {"error": str(e)}

        # Bug scanner
        try:
            bs = BugScanner()
            bs.load()
            reports["bugs"] = bs.summary()
        except Exception as e:
            reports["bugs"] = {"error": str(e)}

        # Review
        try:

            rev = CodeReviewer()
            rev.load()
            reports["review"] = rev.review_all()
        except Exception as e:
            reports["review"] = {"error": str(e)}

        # Patterns
        try:

            pd_obj = PatternDetector()
            pd_obj.load()
            reports["patterns"] = pd_obj.detect()
        except Exception as e:
            reports["patterns"] = {"error": str(e)}

        # AI yorumlama
        fmt.print_info("🤖 AI raporu yorumluyor...")
        interpreter = AIRiskInterpreter()
        risk_report = interpreter.analyze(reports)

        # Output
        if args.json:

            print(_json.dumps(risk_report.to_dict(), indent=2, ensure_ascii=False))
        elif args.output:
            interpreter.save(risk_report, args.output)
            fmt.print_success(f"Rapor kaydedildi: {args.output}")
        else:
            fmt.console.print(risk_report.markdown)

        return 0
    except ImportError as e:
        fmt.print_error(f"Gerekli modul yuklenemedi: {e}")
        return 1
    except Exception as e:
        fmt.print_error(f"AI yorumlama hatasi: {e}")
        return 1
