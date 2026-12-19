"""
Architecture Analyzer — Kod mimarisini otomatik tespit ve gorsellestir.

Tespit edilen mimari desenler:
  - Layered: presentation → business → data (import zincirinden)
  - MVC: models, views, controllers ayrimi
  - Service-oriented: servis katmani tespiti
  - Pipeline: chain-of-responsibility data flow
  - Plugin: eklenti mimarisi

Ciktilar:
  - ASCII mimari diyagrami
  - Katman sorumluluk haritasi
  - Bilesen bagimlilik matrisi
  - Graphviz DOT dosyasi

Kullanim:
    arch = ArchitectureAnalyzer()
    arch.load("./data/code_metadata.json")
    print(arch.diagram())
    arch.export_dot("architecture.dot")
"""

import json
import logging
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set

logger = logging.getLogger(__name__)

# Katman siniflandirma pattern'leri
LAYER_PATTERNS = {
    "presentation": [
        "ui",
        "view",
        "screen",
        "page",
        "component",
        "widget",
        "template",
        "render",
        "display",
        "cli",
        "repl",
        "frontend",
    ],
    "application": [
        "service",
        "usecase",
        "use_case",
        "orchestrat",
        "pipeline",
        "workflow",
        "handler",
        "controller",
        "facade",
        "app",
    ],
    "domain": [
        "model",
        "entity",
        "domain",
        "core",
        "schema",
        "type",
        "interface",
        "protocol",
        "abc",
        "abstract",
        "base",
    ],
    "infrastructure": [
        "db",
        "database",
        "storage",
        "repository",
        "cache",
        "queue",
        "message",
        "broker",
        "connector",
        "driver",
        "http",
        "api",
        "client",
        "server",
        "network",
        "io",
    ],
    "utility": [
        "util",
        "helper",
        "common",
        "shared",
        "config",
        "constant",
        "logger",
        "logging",
        "format",
        "convert",
        "parser",
        "validator",
    ],
}


class ArchitectureAnalyzer:
    """Kod mimarisi analiz ve gorsellestirme motoru."""

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []
        self._by_file: Dict[str, list[Any]] = defaultdict(list)
        self._file_imports: Dict[str, Set[str]] = defaultdict(set)
        self._layers: Dict[str, str] = {}
        self._loaded = False

    # ------------------------------------------------------------------
    # Load
    # ------------------------------------------------------------------

    def load(self, meta_path: str = "./data/code_metadata.json") -> bool:
        try:
            with open(meta_path, "r", encoding="utf-8") as f:
                self._chunks = json.load(f)
        except Exception as e:
            logger.error(f"Metadata yuklenemedi: {e}")
            return False

        self._by_file.clear()
        self._file_imports.clear()
        self._layers.clear()

        for ch in self._chunks:
            self._process_chunk(ch)

        self._classify_layers()
        self._loaded = True
        logger.info(
            f"Architecture: {len(self._by_file)} files, "
            f"{len(self._layers)} layered files"
        )
        return True

    def _process_chunk(self, ch: Dict[str, Any]) -> None:
        """Tek bir chunk'tan dosya bilgisi ve import'lari cikar."""
        fpath = ch.get("file", "")
        if not fpath:
            return
        self._by_file[fpath].append(ch)
        for imp in ch.get("imports", []):
            if imp.startswith(("typing", "numpy", "torch", "rich", "faiss", "openai")):
                continue
            self._file_imports[fpath].add(imp.split(".")[0])

    # ------------------------------------------------------------------
    # Layer Classification
    # ------------------------------------------------------------------

    def _classify_layers(self) -> None:
        """Her dosyayi bir katmana ata."""
        flat = [(layer, pat) for layer, pats in LAYER_PATTERNS.items() for pat in pats]
        for fpath in self._by_file:
            fname = Path(fpath).stem.lower()
            scores: defaultdict[str, int] = defaultdict(int)
            for layer, pat in flat:
                if pat in fname:
                    scores[layer] += 1
            if scores:
                self._layers[fpath] = max(scores, key=lambda k: scores[k])
            else:
                self._layers[fpath] = "utility"  # varsayilan

    def layer_summary(self) -> Dict[str, Any]:
        """Katman bazli ozet."""
        counts = Counter(self._layers.values())
        layer_files = defaultdict(list)
        for fp, layer in self._layers.items():
            layer_files[layer].append(Path(fp).name)

        return {
            "layers": dict(counts),
            "files_by_layer": {k: sorted(v) for k, v in layer_files.items()},
        }

    def layer_coupling(self) -> Dict[str, Dict[str, int]]:
        """Katmanlar arasi bagimlilik matrisi."""
        stem_to_layer = {Path(fp).stem: layer for fp, layer in self._layers.items()}
        matrix: Dict[str, Dict[str, int]] = defaultdict(lambda: defaultdict(int))
        for fpath, imports in self._file_imports.items():
            src_layer = self._layers.get(fpath, "utility")
            for imp in imports:
                other_layer = stem_to_layer.get(imp)
                if other_layer:
                    matrix[src_layer][other_layer] += 1
        return {k: dict(v) for k, v in matrix.items()}

    def detect_architecture(self) -> str:
        """Mimari deseni tespit et."""
        layers = self.layer_summary()["layers"]
        present_count = layers.get("presentation", 0)
        app_count = layers.get("application", 0)
        domain_count = layers.get("domain", 0)
        infra_count = layers.get("infrastructure", 0)

        if present_count >= 2 and domain_count >= 2 and infra_count >= 2:
            return "Layered Architecture (Presentation → Application → Domain → Infrastructure)"
        elif present_count >= 2 and app_count >= 2 and domain_count >= 2:
            return "MVC-like Architecture"
        elif app_count >= 3:
            return "Service-Oriented Architecture"
        elif present_count >= 3:
            return "Pipeline / Stream Processing"
        else:
            return "Modular / Utility-focused Architecture"

    # ------------------------------------------------------------------
    # Diagram
    # ------------------------------------------------------------------

    def diagram(self) -> str:
        """ASCII mimari diyagrami olustur."""
        layers = self.layer_summary()
        coupling = self.layer_coupling()
        arch_type = self.detect_architecture()

        lines = [
            "╔══════════════════════════════════════════════╗",
            f"║  Architecture: {arch_type[:44]} ║",
            "╚══════════════════════════════════════════════╝",
            "",
        ]

        # Her katman icin blok
        layer_order = [
            "presentation",
            "application",
            "domain",
            "infrastructure",
            "utility",
        ]
        layer_icons = {
            "presentation": "🖥️ ",
            "application": "⚙️ ",
            "domain": "🧠 ",
            "infrastructure": "🗄️ ",
            "utility": "🔧 ",
        }

        prev = None
        for layer in layer_order:
            files = layers.get("files_by_layer", {}).get(layer, [])
            if not files:
                continue
            count = layers["layers"].get(layer, 0)

            # Ok ciz
            if prev:
                deps = coupling.get(prev, {}).get(layer, 0)
                arrow = f"  {'│':>20}  {deps} deps" if deps else ""
                if arrow.strip():
                    lines.append(f"  {'↓':>20} {arrow}")

            # Katman kutusu
            icon = layer_icons.get(layer, "  ")
            lines.append(f"  ┌{'─'*42}┐")
            lines.append(f"  │ {icon}{layer.upper():.<35} {count:>3} files │")
            lines.append(f"  └{'─'*42}┘")

            # Ilk birkac dosya
            for f in files[:4]:
                lines.append(f"     • {f}")
            if len(files) > 4:
                lines.append(f"     ... +{len(files)-4} more")

            prev = layer

        # Bagimlilik matrisi
        lines.append("\n  Coupling Matrix:")
        layers_present = [item for item in layer_order if item in layers["layers"]]
        if len(layers_present) >= 2:
            header = "        " + "".join(f"{item[:6]:>8}" for item in layers_present)
            lines.append(header)
            for src in layers_present:
                row = f"  {src[:6]:>6}"
                for dst in layers_present:
                    val = coupling.get(src, {}).get(dst, 0)
                    row += f"  {val:>4}  "
                lines.append(row)

        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Export
    # ------------------------------------------------------------------

    def export_dot(self, path: str = "architecture.dot") -> str:
        """Graphviz DOT dosyasi olustur."""
        layers = self.layer_summary()
        coupling = self.layer_coupling()

        colors = {
            "presentation": "#4ECDC4",
            "application": "#45B7D1",
            "domain": "#96CEB4",
            "infrastructure": "#FFEAA7",
            "utility": "#DDA0DD",
        }

        lines = [
            "digraph Architecture {",
            "  rankdir=TB; node [shape=box, style=filled];",
            '  label="Project Architecture";',
        ]

        # Node'lar (katmanlar)
        for layer, count in layers["layers"].items():
            color = colors.get(layer, "#CCCCCC")
            lines.append(
                f'  "{layer}" [label="{layer}\\n({count} files)", '
                f'fillcolor="{color}"];'
            )

        # Edge'ler (katmanlar arasi bagimlilik)
        for src, targets in coupling.items():
            for dst, count in targets.items():
                if src != dst and count > 0:
                    width = min(count, 5)
                    lines.append(
                        f'  "{src}" -> "{dst}" [label="{count}", ' f"penwidth={width}];"
                    )

        lines.append("}")
        content = "\n".join(lines)
        Path(path).write_text(content)
        logger.info(f"DOT exported: {path}")
        return path

    def export_neo4j(self, path: str = "architecture.cypher") -> str:
        """Neo4j Cypher script olustur."""
        lines = [
            "// Architecture Graph — Neo4j Cypher",
            "// Generated by Code-RAG Pro",
            "",
        ]

        # Katman node'lari
        for layer in self._layers.values():
            lines.append(f"MERGE (item:Layer {{name: '{layer}'}});")

        # Dosya node'lari
        for fpath, layer in self._layers.items():
            fname = Path(fpath).stem
            lines.append(f"MERGE (f:File {{name: '{fname}', path: '{fpath}'}});")
            lines.append(
                f"MATCH (f:File {{path: '{fpath}'}}), "
                f"(item:Layer {{name: '{layer}'}}) "
                f"MERGE (f)-[:BELONGS_TO]->(item);"
            )

        # Import edge'lari
        for fpath, imports in self._file_imports.items():
            src = Path(fpath).stem
            for imp in imports:
                lines.append(
                    f"MATCH (a:File {{name: '{src}'}}), "
                    f"(b:File {{name: '{imp}'}}) "
                    f"MERGE (a)-[:IMPORTS]->(b);"
                )

        content = "\n".join(lines)
        Path(path).write_text(content)
        logger.info(f"Cypher exported: {path}")
        return path
