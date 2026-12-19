"""E5: Dogal dilde dosya siralamasi — 'bu soruyla ilgili dosyalar hangileri?'"""

import argparse
import json
import os

from output_formatter import OutputFormatter
from rich import box
from rich.table import Table


def cmd_files(args: argparse.Namespace) -> int:
    """Sorguyla en ilintili dosyalari vektor benzerligine gore siralar."""
    fmt = OutputFormatter()
    try:
        from file_ranker import FileRanker

        ranker = FileRanker(args.meta or "./data/code_metadata.json")
        sonuc = ranker.rank(args.soru, top=args.top, min_score=args.min_score)
    except FileNotFoundError as e:
        fmt.print_error(str(e))
        return 1
    except RuntimeError as e:
        if "askiyada" in str(e):
            fmt.print_error(
                "Embedder askida: LLM katmani kapali (C1 varsayilani). "
                'Dogal dil siralama icin: KSCAN_LLM=1 kscan files "soru"'
            )
        else:
            fmt.print_error(f"Embedding yapilamadi: {e}")
        return 1
    except Exception as e:  # noqa: BLE001 — CLI'da kullaniciya acik hata ver
        fmt.print_error(f"Dosya siralama hatasi: {e}")
        return 1

    if args.json:
        print(json.dumps(sonuc, indent=2, ensure_ascii=False))
        return 0

    dosyalar = sonuc.get("dosyalar", [])
    ist = sonuc.get("istatistik", {})
    if not dosyalar:
        fmt.print_error(
            "Eslesme bulunamadi (metadata bos veya --min esigi yuksek olabilir)."
        )
        return 0

    # Sonuclardaki dosyalarin ortak koku (proje koku) baz alinir —
    # meta dizininden goreli yol '..' dolugu uretirdi (kullanici dogrultusu).
    denenen = [d["dosya"] for d in dosyalar]
    try:
        proje_kok = os.path.commonpath(denenen)
        if not os.path.isdir(proje_kok):
            proje_kok = os.path.dirname(proje_kok)
    except ValueError:
        proje_kok = ""

    def _kisa(yol: str) -> str:
        if proje_kok:
            try:
                return os.path.relpath(yol, proje_kok)
            except ValueError:
                return yol
        return yol

    table = Table(title="En ilintili dosyalar", box=box.ROUNDED)
    table.add_column("#", style="dim", justify="right")
    table.add_column("Dosya", style="cyan")
    table.add_column("Skor", style="green", justify="right")
    table.add_column("Tut.", style="green", justify="right")
    table.add_column("En iyi parca", style="magenta")

    for i, d in enumerate(dosyalar, start=1):
        parca = d.get("en_iyi_parca", {})
        fonk = parca.get("fonksiyon") or "-"
        satir = parca.get("baslangic_satir", 0)
        etiket = f"{fonk}:{satir}" if satir else fonk
        table.add_row(
            str(i),
            _kisa(d["dosya"]),
            f"{d['skor']:.3f}",
            f"{d['tutarlilik']:.3f}",
            etiket,
        )

    fmt.console.print(f"\n[bold]Soru:[/bold] {sonuc.get('soru', '')}")
    fmt.console.print(table)
    sure = ist.get("sure_sn", "?")
    orenak = ist.get("orenek_veya_yeni", "?")
    kaynak = ist.get("kaynak", "?")
    model = ist.get("model", "?")
    fmt.console.print(
        f"[dim]{ist.get('chunk', 0)} chunk / {ist.get('toplam_dosya', 0)} dosya | "
        f"ornek {orenak} | kaynak {kaynak} ({model}) | sure {sure}sn[/dim]"
    )
    return 0
