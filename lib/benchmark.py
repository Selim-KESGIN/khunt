"""
Benchmark Runner — Faz 4.
Zaman icinde proje sagligini takip eder, trend analizi yapar.

Kullanim:
    br = BenchmarkRunner()
    result = br.run("/path/to/project")
    br.save("benchmark_history.json")
    trend = br.trend()
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

HISTORY_PATH = "./data/benchmark_history.json"


class BenchmarkRunner:
    """Proje benchmark ve trend analizi."""

    def __init__(self, meta_path: Optional[str] = None) -> None:
        self.meta_path = meta_path or "./data/code_metadata.json"

    def run(self, project_path: str = ".") -> Dict[str, Any]:
        """Benchmark calistir ve sonuclari dondur."""
        from bug_scanner import BugScanner
        from dashboard import HealthDashboard
        from insights import Insights

        dash = HealthDashboard(self.meta_path)
        dash.load()
        health = dash.compute_score()

        ins = Insights()
        ins.load(self.meta_path)
        summary = ins.summary()

        bs = BugScanner()
        bs.load(self.meta_path)
        bug_summary = bs.summary()

        debt = dash.calculate_technical_debt()

        return {
            "timestamp": datetime.now().isoformat(),
            "project": str(Path(project_path).resolve()),
            "scores": {
                "overall": health.get("overall_score", 0),
                "code_quality": health.get("components", {}).get("code_quality", 0),
                "bugs_found": bug_summary.get("total_bugs", 0),
                "avg_complexity": summary.get("avg_complexity", 0),
                "tech_debt_hours": debt.get("total_hours", 0),
            },
            "meta": {
                "files": summary.get("files", 0),
                "functions": summary.get("functions", 0),
                "chunks": summary.get("chunks", 0),
            },
        }

    def save(self, result: Dict[str, Any], path: str = HISTORY_PATH) -> str:
        """Benchmark sonucunu gecmise ekle."""
        history = self._load_history(path)
        history.append(result)
        # Sadece son 100 sonucu tut
        if len(history) > 100:
            history = history[-100:]
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2, ensure_ascii=False)
        return path

    def trend(self, path: str = HISTORY_PATH) -> Dict[str, Any]:
        """Trend analizi: zaman icinde iyilesme/kotulesme."""
        history = self._load_history(path)
        if len(history) < 2:
            return {"status": "Yetersiz veri", "samples": len(history)}

        first = history[0]["scores"]["overall"]
        last = history[-1]["scores"]["overall"]
        delta = round(last - first, 1)

        bugs_first = history[0]["scores"]["bugs_found"]
        bugs_last = history[-1]["scores"]["bugs_found"]

        return {
            "samples": len(history),
            "first_score": first,
            "last_score": last,
            "delta": delta,
            "trend": (
                "📈 Iyilesiyor"
                if delta > 2
                else "📉 Kotulesiyor" if delta < -2 else "➡️ Stabil"
            ),
            "bugs_delta": bugs_last - bugs_first,
            "first_date": history[0]["timestamp"][:10],
            "last_date": history[-1]["timestamp"][:10],
        }

    def _load_history(self, path: str = HISTORY_PATH) -> List[Dict[str, Any]]:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)  # type: ignore[no-any-return]
        except Exception as e:
            logger.debug(f"Benchmark history could not be loaded: {e}", exc_info=True)
            return []
