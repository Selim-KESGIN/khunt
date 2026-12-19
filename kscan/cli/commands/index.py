import argparse
from pathlib import Path

from output_formatter import OutputFormatter
from rag_engine import RAGEngine


def cmd_index(args: argparse.Namespace) -> int:
    """Kod dizinini olusturur veya gunceller."""
    fmt = OutputFormatter()

    target_path = Path(args.path).resolve()
    if not target_path.exists():
        fmt.print_error(f"Dizin bulunamadi: {args.path}")
        return 1
    if not target_path.is_dir():
        fmt.print_error(f"Hedef bir dizin olmalidir: {args.path}")
        return 1
    try:
        home = Path.home().resolve()
        target_path.relative_to(home)
    except ValueError:
        fmt.print_error(f"security: directory must stay inside your home: {target_path}")
        return 1

    engine = RAGEngine()
    try:
        result = engine.index(
            str(target_path),
            glob_pattern=args.glob,
            batch_size=args.batch_size,
            incremental=args.incremental,
        )
        if "error" in result:
            fmt.print_error(result["error"])
            return 1
        fmt.print_index_stats(result)
        if args.incremental and result.get("skipped", 0) > 0:
            fmt.print_info(f"{result['skipped']} degismeyen dosya atlandi")
        return 0
    finally:
        engine.close()
