"""
Sorgu Gecmisi — SQLite tabanli kalici sorgu kaydi.

Kullanim:
    hist = QueryHistory()
    hist.save(query="auth middleware", results_count=5, method="hybrid", elapsed_ms=230)
    recent = hist.recent(limit=10)
    hist.replay(3)  # 3 numarali sorguyu tekrar et
"""

import logging
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

DB_PATH = "./data/query_history.db"


class QueryHistory:
    """SQLite tabanli sorgu gecmisi.

    Schema:
        id, query, results_count, method, language, elapsed_ms, timestamp
    """

    def __init__(self, db_path: str = DB_PATH) -> None:
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS query_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT NOT NULL,
                    results_count INTEGER DEFAULT 0,
                    method TEXT DEFAULT 'hybrid',
                    language TEXT,
                    elapsed_ms REAL DEFAULT 0,
                    timestamp REAL NOT NULL
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_history_time
                ON query_history(timestamp DESC)
            """)

    def save(
        self,
        query: str,
        results_count: int = 0,
        method: str = "hybrid",
        language: Optional[str] = None,
        elapsed_ms: float = 0,
    ) -> int:
        """Sorguyu kaydet, ID dondur."""
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.execute(
                """INSERT INTO query_history (query, results_count, method, language, elapsed_ms, timestamp)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (query, results_count, method, language, elapsed_ms, time.time()),
            )
            return cur.lastrowid or 0

    def recent(self, limit: int = 10) -> List[Dict[str, Any]]:
        """En son sorgulari getir."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                "SELECT * FROM query_history ORDER BY timestamp DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def get(self, query_id: int) -> Optional[Dict[str, Any]]:
        """ID'ye gore sorgu getir."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute(
                "SELECT * FROM query_history WHERE id = ?", (query_id,)
            ).fetchone()
        return dict(row) if row else None

    def stats(self) -> Dict[str, Any]:
        """Gecmis istatistikleri."""
        with sqlite3.connect(self.db_path) as conn:
            total = conn.execute("SELECT COUNT(*) FROM query_history").fetchone()[0]
            methods = conn.execute(
                "SELECT method, COUNT(*) FROM query_history GROUP BY method"
            ).fetchall()
            langs = conn.execute(
                "SELECT language, COUNT(*) FROM query_history WHERE language IS NOT NULL GROUP BY language"
            ).fetchall()
        return {
            "total_queries": total,
            "methods": dict(methods),
            "languages": dict(langs),
        }

    def clear(self) -> None:
        """Tum gecmisi sil."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM query_history")
            logger.info("Sorgu gecmisi temizlendi")
