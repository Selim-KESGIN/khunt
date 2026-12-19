"""
Domain Plugin Framework — Faz 9.
Moduler, istege bagli domain-spesifik analizor eklenti sistemi.

Her domain plugin'i su arayuzu uygular:
  - analyze(text) → bulgular
  - domain_name → string
  - is_enabled() → bool

Plugin'ler yapilandirma dosyasindan yuklenir, istege bagli olarak aktif edilir.

Kullanim:
    registry = DomainRegistry()
    registry.discover()
    registry.enable("legal")
    results = registry.analyze(code)
"""

import logging
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class DomainPlugin(ABC):
    """Domain-spesifik analizor temel sinifi."""

    @property
    @abstractmethod
    def domain_name(self) -> str:
        """Domain adi (legal, finance, healthcare, ecommerce...)."""
        ...

    @property
    @abstractmethod
    def display_name(self) -> str:
        """Goruntuleme adi."""
        ...

    @property
    @abstractmethod
    def description(self) -> str:
        """Plugin aciklamasi."""
        ...

    def is_enabled(self) -> bool:
        """Plugin aktif mi? Varsayilan: evet."""
        return True

    @abstractmethod
    def analyze(
        self,
        text: str,
        file_path: str = "",
        metadata: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """Metni analiz et, bulgulari dondur.

        Returns:
            List of findings, each with:
            - rule_id: str
            - severity: str (error/warning/info)
            - message: str
            - location: str (file:line)
            - suggestion: str
        """
        ...

    def get_rules(self) -> List[Dict[str, str]]:
        """Bu plugin'in kurallarini dondur."""
        return []

    def __repr__(self) -> str:
        return f"DomainPlugin({self.domain_name})"


class DomainRegistry:
    """Domain plugin kayit ve yonetim sistemi."""

    def __init__(self) -> None:
        self._plugins: Dict[str, DomainPlugin] = {}
        self._enabled: Dict[str, bool] = {}

    def register(self, plugin: DomainPlugin) -> None:
        """Plugin kaydet."""
        self._plugins[plugin.domain_name] = plugin
        self._enabled[plugin.domain_name] = plugin.is_enabled()
        logger.info(f"Domain plugin kaydedildi: {plugin.domain_name}")

    def unregister(self, domain_name: str) -> None:
        """Plugin kaldir."""
        self._plugins.pop(domain_name, None)
        self._enabled.pop(domain_name, None)

    def enable(self, domain_name: str) -> bool:
        """Plugin'i aktif et."""
        if domain_name in self._plugins:
            self._enabled[domain_name] = True
            return True
        return False

    def disable(self, domain_name: str) -> bool:
        """Plugin'i devre disi birak."""
        if domain_name in self._plugins:
            self._enabled[domain_name] = False
            return True
        return False

    def list_plugins(self) -> List[Dict[str, Any]]:
        """Tum plugin'leri listele."""
        return [
            {
                "domain": p.domain_name,
                "name": p.display_name,
                "description": p.description,
                "enabled": self._enabled.get(p.domain_name, False),
                "rules_count": len(p.get_rules()),
            }
            for p in self._plugins.values()
        ]

    def analyze(
        self, text: str, file_path: str = "", metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Tum aktif plugin'lerle metni analiz et."""
        results: Dict[str, list[Any]] = {}
        for name, plugin in self._plugins.items():
            if self._enabled.get(name, False):
                findings = plugin.analyze(text, file_path, metadata)
                if findings:
                    results[name] = findings
        return results

    def analyze_all(self, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Metadata chunk'larini toplu analiz et."""
        all_findings: Dict[str, list[Any]] = {}
        total = 0

        for ch in chunks:
            text = ch.get("text", "")
            fpath = ch.get("file", "")
            if not text:
                continue
            results = self.analyze(text, fpath, ch)
            for domain, findings in results.items():
                if domain not in all_findings:
                    all_findings[domain] = []
                all_findings[domain].extend(findings)
                total += len(findings)

        return {
            "total_findings": total,
            "by_domain": {
                domain: len(findings) for domain, findings in all_findings.items()
            },
            "findings": all_findings,
        }

    def discover(self, plugin_dir: str = ".") -> int:
        """Plugin dizininden plugin siniflarini otomatik kesfet."""
        import importlib
        import inspect

        p = Path(plugin_dir)
        count = 0
        for py_file in p.glob("*_analyzer.py"):
            try:
                mod_name = py_file.stem
                spec = importlib.util.spec_from_file_location(mod_name, str(py_file))  # type: ignore[attr-defined]
                mod = importlib.util.module_from_spec(spec)  # type: ignore[attr-defined]
                spec.loader.exec_module(mod)

                for name, obj in inspect.getmembers(mod):
                    if (
                        inspect.isclass(obj)
                        and issubclass(obj, DomainPlugin)
                        and obj is not DomainPlugin
                    ):
                        self.register(obj())
                        count += 1
            except Exception as e:
                logger.debug(f"Plugin kesfedilemedi: {py_file}: {e}")
        return count


# Singleton registry
_registry: Optional[DomainRegistry] = None


def get_registry() -> DomainRegistry:
    """Global domain registry (singleton)."""
    global _registry
    if _registry is None:
        _registry = DomainRegistry()
    return _registry
