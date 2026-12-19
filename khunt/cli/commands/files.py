"""E5: In natural language file ranking — 'bu soruyla related files hangileri?'"""

import argparse
import json
import os

from rich import box
from rich.table import Table

from output_formatter import OutputFormatter


def cmd_files(args: argparse.Namespace) -> int:
    """Sorguyla en ilintili files vector benzerligine gore siralar."""
    fmt = OutputFormatter()
    try:
        from file_ranker import FileRanker

        ranker = FileRanker(args.meta or "./data/code_metadata.json")
        sonuc = ranker.rank(args.question, top=args.top, min_score=args.min_score)
    except FileNotFoundError as e:
        fmt.print_error(str(e))
        return 1
    except RuntimeError as e:
        if "suspended" in str(e):
            fmt.print_error(
                "Embedder suspended: the LLM layer is closed (C1 default). "
                'For natural-language ranking: KHUNT_LLM=1 khunt files "question"'
            )
        else:
            fmt.print_error(f"Embedding yapilamadi: {e}")
        return 1
    except Exception as e:  # noqa: BLE001 — CLI'da kullaniciya open error ver
        fmt.print_error(f"Dosya ranking error: {e}")
        return 1

    if args.json:
        print(json.dumps(sonuc, indent=2, ensure_ascii=False))
        return 0

    files = sonuc.get("files", [])
    ist = sonuc.get("istatistik", {})
    if not files:
        fmt.print_error("no matches found (metadata may be empty or the --min threshold too high).")
        return 0

    # Sonuclardaki dosyalarin shared koku (proje koku) baz alinir —
    # meta dizininden relative path '..' dolugu uretirdi (kullanici dogrultusu).
    denenen = [d["file"] for d in files]
    try:
        proje_kok = os.path.commonpath(denenen)
        if not os.path.isdir(proje_kok):
            proje_kok = os.path.dirname(proje_kok)
    except ValueError:
        proje_kok = ""

    def _kisa(path: str) -> str:
        if proje_kok:
            try:
                return os.path.relpath(path, proje_kok)
            except ValueError:
                return path
        return path

    table = Table(title="En ilintili files", box=box.ROUNDED)
    table.add_column("#", style="dim", justify="right")
    table.add_column("Dosya", style="cyan")
    table.add_column("Skor", style="green", justify="right")
    table.add_column("Tut.", style="green", justify="right")
    table.add_column("En iyi piece", style="magenta")

    for i, d in enumerate(files, start=1):
        piece = d.get("en_iyi_parca", {})
        func = piece.get("function") or "-"
        line = piece.get("baslangic_satir", 0)
        label = f"{func}:{line}" if line else func
        table.add_row(
            str(i),
            _kisa(d["file"]),
            f"{d['score']:.3f}",
            f"{d['tutarlilik']:.3f}",
            label,
        )

    fmt.console.print(f"\n[bold]Question:[/bold] {sonuc.get('question', '')}")
    fmt.console.print(table)
    sure = ist.get("sure_sn", "?")
    orenak = ist.get("orenek_veya_yeni", "?")
    source = ist.get("source", "?")
    model = ist.get("model", "?")
    fmt.console.print(
        f"[dim]{ist.get('chunk', 0)} chunk / {ist.get('toplam_dosya', 0)} file | "
        f"ornek {orenak} | source {source} ({model}) | sure {sure}sn[/dim]"
    )
    return 0
