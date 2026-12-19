"""
Rich Terminal Output Formatter.
Pygments syntax highlighting, renkli scores, tablolar.

Usage:
    fmt = OutputFormatter()
    fmt.print_search_results(results)
    fmt.print_index_stats(stats)
    fmt.print_code_chunk(chunk)

Author: Selim Keskin
"""

import logging
from typing import Any, Dict, List

from rich import box
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table
from rich.text import Text

logger = logging.getLogger(__name__)


class OutputFormatter:
    """Rich tabanli terminal output formatlayici.

    Pygments syntax highlighting + renkli score gostergeleri.
    """

    # Dil name -> Pygments lexer mapping
    LANG_TO_LEXER = {
        "python": "python",
        "javascript": "javascript",
        "typescript": "typescript",
        "go": "go",
        "rust": "rust",
        "java": "java",
        "cpp": "cpp",
        "c": "c",
        "ruby": "ruby",
        "php": "php",
        "swift": "swift",
        "kotlin": "kotlin",
        "scala": "scala",
        "sql": "sql",
        "bash": "bash",
        "yaml": "yaml",
        "toml": "toml",
        "json": "json",
        "markdown": "markdown",
    }

    def __init__(self) -> None:
        self.console = Console()

    # ------------------------------------------------------------------
    # Search Results
    # ------------------------------------------------------------------

    def print_search_results(
        self,
        results: List[Dict[str, Any]],
        query: str = "",
        method: str = "",
        elapsed_ms: float = 0,
    ) -> None:
        """Search sonuclarini zengin formatta yazdir.

        Args:
            results: each entry has {score, text, file, start_line, ...}
            query: Orijinal query.
            method: "hybrid" / "vector" / "bm25".
            elapsed_ms: Search suresi (ms).
        """
        if not results:
            self.console.print(
                Panel(
                    "[yellow]No results found.[/yellow]\n" "Try a different query or index more code.",
                    title="Search Sonucu",
                    border_style="yellow",
                )
            )
            return

        # Baslik
        method_label = {
            "hybrid": "Hibrit (BM25+Vector)",
            "vector": "Vektor",
            "bm25": "BM25",
        }
        header = Text()
        if query:
            header.append("Query: ", style="dim")
            header.append(f'"{query}"', style="bold white")
            header.append("\n")
        header.append(f"Metod: {method_label.get(method, method)}", style="cyan")
        header.append(f" | Sonuc: {len(results)}", style="green")
        header.append(f" | Sure: {elapsed_ms:.0f}ms", style="dim")

        self.console.print(Panel(header, border_style="blue"))

        # Her sonuc
        for i, r in enumerate(results):
            self._print_result(i + 1, r)

    def _print_result(self, index: int, result: Dict[str, Any]) -> None:
        """Tek a search sonucunu yazdir."""
        score = result.get("score", 0)
        file_path = result.get("file", "?")
        start = result.get("start_line", 1)
        end = result.get("end_line", start)
        language = result.get("language", "text")
        func_name = result.get("function_name", "")
        cls_name = result.get("class_name", "")
        chunk_type = result.get("chunk_type", "")
        signature = result.get("signature", "")
        docstring = result.get("docstring", "")
        complexity = result.get("complexity", 0)

        # Score rengi
        if score > 0.8:
            score_color = "green"
        elif score > 0.6:
            score_color = "yellow"
        else:
            score_color = "dim"

        # Baslik line
        title_parts = []
        if cls_name:
            title_parts.append(f"[bold cyan]{cls_name}[/bold cyan].")
        if func_name:
            title_parts.append(f"[bold yellow]{func_name}[/bold yellow]")
        if chunk_type:
            title_parts.append(f"[dim]({chunk_type})[/dim]")
        title = " ".join(title_parts) if title_parts else file_path

        # Subtitle
        location = f"[dim]{file_path}[/dim]:[cyan]{start}-{end}[/cyan]"
        info_parts = [location]
        if language:
            info_parts.append(f"[magenta]{language}[/magenta]")
        if complexity > 5:
            info_parts.append(f"[red]CC:{complexity}[/red]")
        info_parts.append(f"[{score_color}]score: {score:.4f}[/{score_color}]")
        subtitle = "  ".join(info_parts)

        # Panel title
        panel_title = f"[#{index}] {title}"

        # Govde
        body = Text()
        if signature:
            body.append(signature, style="bold")
            body.append("\n")
        if docstring:
            # Ilk line show
            first_line = docstring.split("\n")[0][:120]
            body.append(f'"""{first_line}..."""', style="dim italic")
            body.append("\n\n")

        # Kod (syntax highlighted)
        text = result.get("text", "")
        max_lines = 20
        text_lines = text.split("\n")
        if len(text_lines) > max_lines:
            display_text = "\n".join(text_lines[:max_lines])
            display_text += f"\n... ({len(text_lines) - max_lines} more lines)"
        else:
            display_text = text

        lexer = self.LANG_TO_LEXER.get(language, "text")
        syntax = Syntax(display_text, lexer, theme="monokai", line_numbers=False)

        # Combine — Panel'e dogrudan Groups ver
        from rich.console import Group

        content = Group(body, syntax) if str(body) else syntax
        self.console.print(
            Panel(
                content,
                title=panel_title,
                subtitle=subtitle,
                border_style=score_color,
                padding=(1, 2),
            )
        )

    # ------------------------------------------------------------------
    # Index Stats
    # ------------------------------------------------------------------

    def print_index_stats(self, stats: Dict[str, Any]) -> None:
        """Indexleme istatistiklerini tablo olarak yazdir."""
        table = Table(title="Indexleme Sonucu", box=box.ROUNDED)
        table.add_column("Metrik", style="cyan")
        table.add_column("Deger", style="green")

        table.add_row("Dosya", str(stats.get("files", 0)))
        table.add_row("Chunk", str(stats.get("chunks", 0)))
        table.add_row("Sure", f"{stats.get('time_seconds', 0):.1f}s")
        table.add_row("Hiz", f"{stats.get('files_per_second', 0):.1f} file/sn")
        table.add_row("Error", str(stats.get("errors", 0)))

        self.console.print(table)

    def print_status(
        self,
        cfg: Any,
        has_index: bool,
        chunk_count: int,
        llm_ready: bool,
        bm25_count: int = 0,
    ) -> None:
        """Print the system status."""
        import torch

        table = Table(title="Code-RAG Pro — Sistem State", box=box.ROUNDED)
        table.add_column("Bilesen", style="cyan")
        table.add_column("State", style="green")

        # Embedder
        table.add_row("Embedder", f"{cfg.embedder.model_name} @ {cfg.embedder.device}")

        # GPU
        if torch.cuda.is_available():
            props = torch.cuda.get_device_properties(0)
            gb = props.total_memory / (1024**3)
            table.add_row("GPU", f"{props.name} ({gb:.0f} GB)")
        else:
            table.add_row("GPU", "[yellow]CPU modu[/yellow]")

        # Index (vector)
        if has_index:
            if chunk_count > 0:
                table.add_row(
                    "Index",
                    f"[green]{chunk_count} chunk[/green] ({cfg.index.index_type})",
                )
            elif bm25_count > 0:
                table.add_row(
                    "Index",
                    f"[yellow]0 chunk[/yellow] ({cfg.index.index_type}) — vector closed, BM25-only",
                )
            else:
                table.add_row("Index", "[dim]Empty[/dim]")
        else:
            table.add_row("Index", "[dim]Empty[/dim]")

        # BM25 (LLM'siz modda main search katmani)
        if bm25_count > 0:
            table.add_row("BM25", f"[green]{bm25_count} dokuman[/green]")
        elif has_index:
            table.add_row("BM25", "[dim]Empty[/dim]")

        # LLM
        if llm_ready:
            table.add_row("vLLM", f"[green]Ready[/green] ({cfg.llm.base_url})")
        else:
            table.add_row("vLLM", "[yellow]Pending[/yellow]")

        self.console.print(table)

    # ------------------------------------------------------------------
    # Misc
    # ------------------------------------------------------------------

    def print_banner(self) -> None:
        """Karsilama banner'i."""
        self.console.print(
            Panel(
                "[bold cyan]Code-RAG Pro[/bold cyan]\n"
                "[dim]DeepSeek-Coder + BGE-M3 + FAISS — Bellek-Ici Kod RAG[/dim]\n"
                "RTX 5090 32GB VRAM",
                border_style="cyan",
            )
        )

    def print_error(self, message: str) -> None:
        """Print error message."""
        self.console.print(f"[red]✗ {message}[/red]")

    def print_success(self, message: str) -> None:
        self.console.print(f"[green]✓ {message}[/green]")

    def print_warning(self, message: str) -> None:
        """Print warning message."""
        self.console.print(f"[yellow]⚠ {message}[/yellow]")

    def print_info(self, message: str) -> None:
        """Print informational message."""
        self.console.print(f"[dim]ℹ {message}[/dim]")

    def print_help(self) -> None:
        """Print CLI command reference."""
        """Komut referansi."""
        self.console.print(Markdown("""
# Code-RAG Pro — Komutlar

| Komut | Description |
|-------|----------|
| `index <path>` | Kod tabanini tara ve indexle |
| `index --incremental <path>` | Only degisen files indexle |
| `search <query>` | Kod ara (LLM olmadan) |
| `ask <question>` | RAG: ara + LLM answer |
| `stats` | Index istatistikleri |
| `status` | Sistem state |
| `history` | Gecmis queries |
| `history --replay 3` | 3 numarali query tekrar run |

**Ornekler:**
```bash
python cli.py index /home/user/project --incremental
python cli.py search "authentication middleware" --language python
python cli.py ask "How does error handling work?" --top-k 5
```
        """))
