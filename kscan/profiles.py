"""
Multi-Project Profile Manager.
Stores a separate index, metadata and config per project.
Projeler between gecis — tek komutla.

Profil dizin yapisi:
  data/profiles/
    myproject/
      code_index.faiss
      code_metadata.json
      file_hashes.json
      config.json

Usage:
  profiles = ProfileManager()
  profiles.create("myproject", "/path/to/project")
  profiles.switch("myproject")
  profiles.list()

Author: Selim Keskin
"""

import json
import logging
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

PROFILES_DIR = Path("./data/profiles")
CURRENT_LINK = PROFILES_DIR / "_current"


class ProfileManager:
    """Proje profili manager.

    Her profil:
      - Kendi FAISS index'i
      - Kendi metadata JSON'u
      - Kendi file hash cache'i
      - Opsiyonel proje metadata'si

    Active profil: data/profiles/_current symlink'i.
    """

    def __init__(self) -> None:
        PROFILES_DIR.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # CRUD
    # ------------------------------------------------------------------

    def create(self, name: str, project_path: str, description: str = "") -> Dict[str, Any]:
        """New profil create.

        Args:
            name: Profil name (benzersiz).
            project_path: Proje dizini.
            description: Description.

        Returns:
            Profil metadata'si.

        Raises:
            ValueError: Profil zaten varsa.
        """
        profile_dir = PROFILES_DIR / name
        if profile_dir.exists():
            raise ValueError(f"Profil zaten var: {name}")

        profile_dir.mkdir(parents=True)

        meta = {
            "name": name,
            "project_path": str(Path(project_path).resolve()),
            "description": description,
            "index_type": "Flat",
            "chunk_count": 0,
            "file_count": 0,
            "last_indexed": None,
        }
        self._save_meta(name, meta)
        logger.info(f"Profil olusturuldu: {name} → {project_path}")
        return meta

    def delete(self, name: str) -> bool:
        """Profili ve tum verilerini sil."""
        profile_dir = PROFILES_DIR / name
        if not profile_dir.exists():
            return False
        shutil.rmtree(profile_dir)
        # If active profil buysa linki kaldir
        if self.current == name:
            if CURRENT_LINK.exists():
                CURRENT_LINK.unlink()
        logger.info(f"Profil silindi: {name}")
        return True

    def switch(self, name: str) -> bool:
        """Active profili degistir.

        data/ dizinindeki index ve metadata dosyalarini
        profilin kendi dosyalariyla degistirir.
        """
        profile_dir = PROFILES_DIR / name
        if not profile_dir.exists():
            logger.error(f"Profil bulunamadi: {name}")
            return False

        # Once mevcut active profili save
        old = self.current
        if old and old != name:
            self._save_current_to_profile(old)

        # New profilin dosyalarini data/ kokune kopyala
        data_dir = Path("./data")
        for fname in ["code_index.faiss", "code_metadata.json", "file_hashes.json"]:
            src = profile_dir / fname
            dst = data_dir / fname
            if src.exists():
                shutil.copy2(src, dst)

        # Active linki guncelle
        if CURRENT_LINK.exists():
            CURRENT_LINK.unlink()
        try:
            CURRENT_LINK.symlink_to(profile_dir)
        except FileExistsError:
            CURRENT_LINK.unlink()
            CURRENT_LINK.symlink_to(profile_dir)

        logger.info(f"Profil degistirildi: {old or 'none'} → {name}")
        return True

    @property
    def current(self) -> Optional[str]:
        """Active profilin name."""
        if CURRENT_LINK.exists() and CURRENT_LINK.is_symlink():
            return CURRENT_LINK.resolve().name
        return None

    def list(self) -> List[Dict[str, Any]]:
        """Tum profilleri listele."""
        profiles = []
        for d in sorted(PROFILES_DIR.iterdir()):
            if d.is_dir() and not d.name.startswith("_"):
                meta = self._load_meta(d.name)
                meta["is_active"] = self.current == d.name
                profiles.append(meta)
        return profiles

    def get(self, name: str) -> Optional[Dict[str, Any]]:
        """Profil metadata'sini getir."""
        return self._load_meta(name)

    def update(self, name: str, **kwargs: Any) -> None:
        """Profil metadata'sini guncelle."""
        meta = self._load_meta(name)
        meta.update(kwargs)
        self._save_meta(name, meta)

    # ------------------------------------------------------------------
    # Index Sync
    # ------------------------------------------------------------------

    def save_index(self, chunk_count: int, file_count: int) -> None:
        """Index dosyalarini active profile save."""
        current = self.current
        if not current:
            return
        profile_dir = PROFILES_DIR / current
        data_dir = Path("./data")
        for fname in ["code_index.faiss", "code_metadata.json", "file_hashes.json"]:
            src = data_dir / fname
            dst = profile_dir / fname
            if src.exists():
                shutil.copy2(src, dst)

        import datetime

        self.update(
            current,
            chunk_count=chunk_count,
            file_count=file_count,
            last_indexed=datetime.datetime.now().isoformat(),
        )

    def _save_current_to_profile(self, name: str) -> None:
        """Active index dosyalarini profile save."""
        if not name:
            return
        profile_dir = PROFILES_DIR / name
        profile_dir.mkdir(parents=True, exist_ok=True)
        data_dir = Path("./data")
        for fname in ["code_index.faiss", "code_metadata.json", "file_hashes.json"]:
            src = data_dir / fname
            dst = profile_dir / fname
            if src.exists():
                shutil.copy2(src, dst)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _meta_path(self, name: str) -> Path:
        return PROFILES_DIR / name / "config.json"

    def _load_meta(self, name: str) -> Dict[str, Any]:
        path = self._meta_path(name)
        if path.exists():
            with open(path) as f:
                return json.load(f)  # type: ignore[no-any-return]
        return {"name": name, "project_path": "?", "chunk_count": 0}

    def _save_meta(self, name: str, meta: Dict[str, Any]) -> None:
        path = self._meta_path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            json.dump(meta, f, indent=2, ensure_ascii=False)
