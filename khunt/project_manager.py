"""
Multi-Project Manager — Faz 16.
Multiple proje yonetimi, projeler between gecis ve karsilastirma.

A separate index, metadata and configuration per project.
Global registry uzerinden proje adding, silme, gecis.

Usage:
    mgr = ProjectManager()
    mgr.add("my-project", "/path/to/project")
    mgr.switch("my-project")
    score = mgr.current_score()
    comparison = mgr.compare(["proj1", "proj2"])

Author: Selim Keskin
"""

import json
import logging
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

REGISTRY_PATH = "./data/projects.json"


@dataclass
class ProjectInfo:
    """A projenin kayit bilgisi."""

    name: str
    path: str
    added_at: str = ""
    last_indexed: str = ""
    file_count: int = 0
    chunk_count: int = 0
    score: float = 0.0
    grade: str = "?"
    description: str = ""


class ProjectManager:
    """Multiple proje yonetim sistemi."""

    def __init__(self, registry_path: str = REGISTRY_PATH) -> None:
        self._registry_path = Path(registry_path)
        self._projects: Dict[str, ProjectInfo] = {}
        self._current: Optional[str] = None
        self._load()

    def _load(self) -> None:
        try:
            if self._registry_path.exists():
                data = json.loads(self._registry_path.read_text())
                for pdata in data.get("projects", []):
                    info = ProjectInfo(**pdata)
                    self._projects[info.name] = info
                self._current = data.get("current")
        except Exception:
            logger.debug("Failed to load project registry — starting fresh")

    def _save(self) -> None:
        self._registry_path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "projects": [
                {
                    "name": p.name,
                    "path": p.path,
                    "added_at": p.added_at,
                    "last_indexed": p.last_indexed,
                    "file_count": p.file_count,
                    "chunk_count": p.chunk_count,
                    "score": p.score,
                    "grade": p.grade,
                    "description": p.description,
                }
                for p in self._projects.values()
            ],
            "current": self._current,
        }
        self._registry_path.write_text(json.dumps(data, indent=2, ensure_ascii=False))

    def add(self, name: str, path: str, description: str = "") -> Dict[str, Any]:
        """New proje add."""
        p = Path(path).resolve()
        if not p.exists():
            return {"error": f"Dizin bulunamadi: {path}"}

        info = ProjectInfo(
            name=name,
            path=str(p),
            added_at=datetime.now().isoformat(),
            description=description,
        )
        self._projects[name] = info
        if not self._current:
            self._current = name
        self._save()
        return {"success": True, "name": name, "path": str(p)}

    def remove(self, name: str) -> Dict[str, Any]:
        """Proje kaldir."""
        if name not in self._projects:
            return {"error": f"Proje bulunamadi: {name}"}
        del self._projects[name]
        if self._current == name:
            self._current = next(iter(self._projects), None)
        self._save()
        return {"success": True}

    def switch(self, name: str) -> Dict[str, Any]:
        """Active projeyi degistir."""
        if name not in self._projects:
            return {"error": f"Proje bulunamadi: {name}"}
        self._current = name
        self._save()
        return {"success": True, "current": name}

    def current(self) -> Optional[ProjectInfo]:
        """Active proje bilgisini dondur."""
        if self._current:
            return self._projects.get(self._current)
        return None

    def list_projects(self) -> List[Dict[str, Any]]:
        """Tum projeleri listele."""
        return [
            {
                "name": p.name,
                "path": p.path,
                "score": p.score,
                "grade": p.grade,
                "files": p.file_count,
                "chunks": p.chunk_count,
                "current": p.name == self._current,
                "added": p.added_at[:10] if p.added_at else "",
                "last_indexed": p.last_indexed[:16] if p.last_indexed else "",
                "description": p.description,
            }
            for p in self._projects.values()
        ]

    def update_stats(self, name: Optional[str] = None) -> Dict[str, Any]:
        """Proje istatistiklerini guncelle (indeksleme sonrasi)."""
        target = name or self._current
        if not target or target not in self._projects:
            return {"error": "Proje bulunamadi"}

        info = self._projects[target]
        meta_path = Path("./data/code_metadata.json")
        try:
            if meta_path.exists():
                chunks = json.loads(meta_path.read_text())
                info.file_count = len(set(c.get("file", "") for c in chunks))
                info.chunk_count = len(chunks)
                info.last_indexed = datetime.now().isoformat()
        except Exception:
            logger.debug("Failed to load project registry — starting fresh")

        # Get score
        try:
            from dashboard import HealthDashboard

            dash = HealthDashboard()
            dash.load()
            health = dash.compute_score()
            info.score = health.get("overall_score", 0)
            info.grade = health.get("grade", "?")
        except Exception:
            logger.debug("Failed to load project registry — starting fresh")

        self._save()
        return {
            "name": target,
            "files": info.file_count,
            "chunks": info.chunk_count,
            "score": info.score,
            "grade": info.grade,
        }

    def compare(self, names: Optional[List[str]] = None) -> Dict[str, Any]:
        """Projeleri karsilastir."""
        targets = names or list(self._projects.keys())
        if len(targets) < 2:
            return {"error": "Karsilastirma icin en az 2 proje required"}

        result: Dict[str, Any] = {"projects": [], "comparison": {}}
        best_score: float = 0
        best_name = ""

        for name in targets:
            if name not in self._projects:
                continue
            p = self._projects[name]
            result["projects"].append(
                {
                    "name": p.name,
                    "score": p.score,
                    "grade": p.grade,
                    "files": p.file_count,
                    "chunks": p.chunk_count,
                }
            )
            if p.score > best_score:
                best_score = p.score
                best_name = p.name

        result["comparison"] = {
            "best": best_name,
            "best_score": best_score,
            "avg_score": round(
                sum(p.get("score", 0) for p in result["projects"]) / max(len(result["projects"]), 1),
                1,
            ),
        }
        return result

    def current_score(self) -> Dict[str, Any]:
        """Return the score of the active project."""
        info = self.current()
        if not info:
            return {"error": "Aktif proje yok"}
        return {
            "name": info.name,
            "score": info.score,
            "grade": info.grade,
            "files": info.file_count,
            "chunks": info.chunk_count,
        }


# Singleton
_manager: Optional[ProjectManager] = None


def get_project_manager() -> ProjectManager:
    global _manager
    if _manager is None:
        _manager = ProjectManager()
    return _manager
