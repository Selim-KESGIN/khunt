"""refactor — Refactoring suggestions command."""

import argparse
from pathlib import Path

from output_formatter import OutputFormatter


def _print_suggestion(fmt: OutputFormatter, s, sev_icon: dict) -> None:
    """Tek bir önerinin detaylarını ekrana yazdırır."""
    icon = sev_icon.get(s.severity, "•")
    fmt.console.print(f"\n{icon} [bold cyan]{s.title}[/bold cyan] [{s.effort}]")
    fmt.console.print(f"  [dim]{s.location}[/dim]")
    fmt.console.print("  [yellow]Before:[/yellow]")
    for line in s.before.split("\n")[:4]:
        fmt.console.print(f"    [dim]{line[:100]}[/dim]")
    fmt.console.print("  [green]After:[/green]")
    for line in s.after.split("\n")[:6]:
        fmt.console.print(f"    {line[:100]}")
    fmt.console.print(f"  [dim]Why: {s.explanation}[/dim]")


def _validate_suggestion(validator, s, fmt: OutputFormatter) -> dict:
    """Öneriyi doğrular ve sonuç ekran çıktılarını basar."""
    vresult = validator.validate(s.before, s.after)
    status = (
        "✅"
        if vresult["pass_rate"] >= 75
        else "❌" if vresult["pass_rate"] < 50 else "⚠️"
    )
    fmt.console.print(f"\n  {status} Validation: {vresult['pass_rate']}%")
    fmt.console.print(
        f"     Syntax: {'✅' if vresult['syntax_valid'] else '❌'} | "
        f"Bugs: {'✅' if vresult['no_new_bugs'] else '❌'} | "
        f"Behavior: {'✅' if vresult['preserves_behavior'] else '❌'} | "
        f"Imports: {'✅' if vresult['imports_complete'] else '❌'}"
    )
    if vresult.get("issues"):
        for issue in vresult["issues"]:
            fmt.console.print(f"     [dim]→ {issue}[/dim]")
    return vresult


def _apply_single_suggestion(s, engine, fmt: OutputFormatter) -> bool:
    """Tek bir öneriyi hedef dosyaya uygular."""
    target_file = (
        s.location.split(":")[0].strip() if ":" in s.location else s.location.strip()
    )
    if not target_file or not Path(target_file).exists():
        fn_name = s.title.replace("Refactor ", "").split(" in ")[0].strip()
        if not fn_name:
            fmt.console.print(f"[yellow]⚠ Dosya bulunamadi: {s.location}[/yellow]")
            return False
        engine.load()
        for ch in engine._chunks:
            if ch.get("function_name") == fn_name:
                target_file = ch.get("file", "")
                break

    if not target_file or not Path(target_file).exists():
        fmt.console.print(f"[yellow]⚠ Dosya bulunamadi: {s.location}[/yellow]")
        return False

    try:
        source = Path(target_file).read_text(encoding="utf-8")
        import re as _re

        fn_match = _re.search(r"def\s+(\w+)\s*\(", s.before)
        if not fn_match:
            return False
        fn_name = fn_match.group(1)

        from self_perfect import replace_function_in_file

        new_source = replace_function_in_file(source, fn_name, s.after)
        if new_source is None:
            fmt.console.print(
                f"[yellow]⚠ Degistirilemedi: {fn_name} in {target_file}[/yellow]"
            )
            return False

        Path(target_file).write_text(new_source, encoding="utf-8")
        fmt.console.print(f"[green]✅ Uygulandi: {fn_name} in {target_file}[/green]")
        return True
    except Exception as e:
        fmt.console.print(f"[red]❌ Hata ({target_file}): {e}[/red]")
        return False


def _get_suggestions_to_apply(
    args, suggestions, passed_count, fmt: OutputFormatter
) -> list:
    """Uygulanacak doğrulanmış öneri listesini hazırlar."""
    from validator import RefactoringValidator

    validator = RefactoringValidator()
    if not args.validate:
        fmt.print_warning(
            "--apply icin --validate de gerekli. Once dogrulama yapiliyor..."
        )
        passed_suggestions = []
        for s in suggestions[:15]:
            vresult = validator.validate(s.before, s.after)
            if vresult["pass_rate"] >= 75:
                passed_suggestions.append((s, vresult))
        return passed_suggestions

    suggestions_to_apply = [
        (s, {}) for i, s in enumerate(suggestions[:15]) if i < passed_count
    ]
    validated = []
    for s, _ in suggestions_to_apply:
        vresult = validator.validate(s.before, s.after)
        if vresult["pass_rate"] >= 75:
            validated.append((s, vresult))
    return validated


def _cmd_target_default(engine, target: str, args) -> list:
    """Belirli bir hedef fonksiyon/modül için LLM'li veya normal analizi yürütür."""
    return engine.analyze_with_llm(target) if args.llm else engine.analyze(target)


def _cmd_all(engine, target: str, args) -> list:
    """Tüm projeyi analiz eden işleyici."""
    return engine.analyze_all()


def cmd_refactor(args: "argparse.Namespace") -> int:
    """Refactoring onerileri."""
    fmt = OutputFormatter()
    from refactor import RefactorEngine

    engine = RefactorEngine()
    if not engine.load():
        fmt.print_error("Metadata bulunamadi.")
        return 1

    HANDLERS = {
        "all": _cmd_all,
    }

    if args.file:
        suggestions = engine.analyze_file(args.file)
    else:
        # Belirtilen alt komutlar (search, bugs vb.) veya doğrudan hedef isimleri default işleyiciye yönlendirilir
        handler = HANDLERS.get(args.target, _cmd_target_default)
        suggestions = handler(engine, args.target, args)

    if not suggestions:
        fmt.console.print("[green]No suggestions — code looks clean![/green]")
        return 0

    validator = None
    if args.validate:
        from validator import RefactoringValidator

        validator = RefactoringValidator()

    sev_icon = {"error": "🔴", "warning": "🟡", "info": "ℹ️"}
    passed_count = 0
    failed_count = 0

    for s in suggestions[:15]:
        _print_suggestion(fmt, s, sev_icon)
        if args.validate:
            vresult = _validate_suggestion(validator, s, fmt)
            if vresult["pass_rate"] >= 75:
                passed_count += 1
            else:
                failed_count += 1

    if args.validate:
        total = passed_count + failed_count
        fmt.console.print(
            f"\n[bold]Validation Summary:[/bold] {passed_count}/{total} passed "
            f"({round(passed_count/max(total, 1)*100)}%)"
        )

    if args.apply:
        suggestions_to_apply = _get_suggestions_to_apply(
            args, suggestions, passed_count, fmt
        )
        if not suggestions_to_apply:
            fmt.console.print("[yellow]Uygulanabilir oneri bulunamadi.[/yellow]")
            return 0

        fmt.console.print(
            f"\n[bold]⚡ {len(suggestions_to_apply)} oneri uygulaniyor...[/bold]"
        )
        from self_perfect import create_project_backup

        backup_path = create_project_backup()
        fmt.console.print(f"[dim]📦 Yedek: {backup_path}[/dim]")

        applied = sum(
            1
            for s, _ in suggestions_to_apply
            if _apply_single_suggestion(s, engine, fmt)
        )
        skipped = len(suggestions_to_apply) - applied

        fmt.console.print(
            f"\n[bold]Sonuc:[/bold] {applied} uygulandi, {skipped} atlandi"
        )
        if applied > 0:
            fmt.console.print(
                "[yellow]⚠ Testleri calistirarak dogrulama yapmaniz onerilir.[/yellow]"
            )

    return 0
