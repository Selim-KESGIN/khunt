"""lint — Flake8 + Mypy denetleme komutu."""

import argparse
import json as _json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict

from output_formatter import OutputFormatter

_PYTHON = os.environ.get("CODE_RAG_PYTHON", sys.executable)
_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
_EXCLUDE = (
    "(__pycache__,.mypy_cache,.pytest_cache,data,models,logs,static,templates,backup)"
)


def _run_tool(name: str, args: list[str], target: str) -> Dict[str, Any]:
    cmd = [_PYTHON, "-m", name] + args + [target]
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=120, cwd=str(_PROJECT_ROOT)
        )
        return {
            "name": name,
            "exit_code": result.returncode,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
        }
    except subprocess.TimeoutExpired:
        return {
            "name": name,
            "exit_code": -1,
            "stdout": "",
            "stderr": f"{name} zaman aşımına uğradı",
        }
    except FileNotFoundError:
        return {
            "name": name,
            "exit_code": -2,
            "stdout": "",
            "stderr": f"{name} bulunamadı",
        }


def _parse_flake8_issues(output: str) -> list[Dict[str, Any]]:
    issues: list[Dict[str, Any]] = []
    for line in output.strip().split("\n"):
        if not line.strip():
            continue
        parts = line.split(":", 3)
        if len(parts) >= 3:
            issues.append(
                {
                    "file": parts[0].strip(),
                    "line": parts[1].strip(),
                    "code": parts[2].strip() if len(parts) > 2 else "",
                    "message": parts[3].strip() if len(parts) > 3 else "",
                }
            )
    return issues


def _run_flake8(
    args: "argparse.Namespace",
    fmt: OutputFormatter,
    target: str,
    results: Dict[str, Any],
) -> int:
    if args.skip_flake8:
        return 0
    fmt.console.print("\n[bold]🔍 Flake8[/bold]")
    flake8_args = [f"--max-line-length={args.max_line_length}", "--count"]
    if args.exclude:
        flake8_args.extend(["--exclude", args.exclude])
    flake8_result = _run_tool("flake8", flake8_args, target)
    results["flake8"] = flake8_result
    if flake8_result["exit_code"] == -2:
        fmt.print_warning("Flake8 bulunamadı, atlanıyor.")
        return 0
    if flake8_result["exit_code"] == 0:
        fmt.console.print("  [green]✅ Flake8 temiz[/green]")
        return 0
    issues = _parse_flake8_issues(flake8_result["stdout"])
    results["issues"].extend(issues)
    fmt.console.print(f"  [red]❌ {len(issues)} flake8 hatası[/red]")
    return 1


def _run_mypy(
    args: "argparse.Namespace",
    fmt: OutputFormatter,
    target: str,
    results: Dict[str, Any],
) -> int:
    if args.skip_mypy:
        return 0
    fmt.console.print("\n[bold]🔍 Mypy[/bold]")
    mypy_args = ["--ignore-missing-imports"]
    if args.strict:
        mypy_args.append("--strict")
    mypy_result = _run_tool("mypy", mypy_args, target)
    results["mypy"] = mypy_result
    if mypy_result["exit_code"] == -2:
        fmt.print_warning("Mypy bulunamadı, atlanıyor.")
        return 0
    if mypy_result["exit_code"] == 0:
        fmt.console.print("  [green]✅ Mypy temiz[/green]")
        return 0
    error_count = mypy_result["stdout"].count("error:")
    fmt.console.print(f"  [red]❌ {error_count} mypy hatası[/red]")
    if not args.json:
        for line in mypy_result["stdout"].split("\n")[:20]:
            if line.strip():
                fmt.console.print(f"    {line.strip()}")
    return 1


def _run_fix(args: "argparse.Namespace", fmt: OutputFormatter, target: str) -> None:
    if not args.fix or args.skip_flake8:
        return
    fmt.console.print("\n[bold]🔧 Otomatik düzeltme (black + isort)[/bold]")
    for tool_name in ["black", "isort"]:
        fix_result = _run_tool(tool_name, [], target)
        if fix_result["exit_code"] == -2:
            fmt.print_warning(f"{tool_name} bulunamadı, atlanıyor.")
        elif fix_result["exit_code"] == 0:
            fmt.console.print(f"  [green]✅ {tool_name} tamamlandı[/green]")
        else:
            fmt.console.print(
                f"  [red]❌ {tool_name} hata: {fix_result['stderr'][:80]}[/red]"
            )


def cmd_lint(args: "argparse.Namespace") -> int:
    fmt = OutputFormatter()
    target = args.dir or args.file or str(_PROJECT_ROOT)
    if args.file and not Path(args.file).exists():
        fmt.print_error(f"Dosya bulunamadı: {args.file}")
        return 1
    if args.dir and not Path(args.dir).exists():
        fmt.print_error(f"Dizin bulunamadı: {args.dir}")
        return 1
    results: Dict[str, Any] = {"flake8": None, "mypy": None, "issues": []}
    overall = 0
    overall |= _run_flake8(args, fmt, target, results)
    overall |= _run_mypy(args, fmt, target, results)
    _run_fix(args, fmt, target)
    if args.json:
        print(_json.dumps(results, indent=2, ensure_ascii=False))
    else:
        fmt.console.print("\n[bold]━━ Lint Sonuçları ━━[/bold]")
        if overall == 0:
            fmt.console.print("[green]✅ Tüm kontroller başarılı[/green]")
        else:
            fmt.console.print(f"[red]❌ {len(results['issues'])} sorun bulundu[/red]")
    return overall
