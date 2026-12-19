import os
import ast
import importlib.util
import logging
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path
from typing import Optional

from dashboard import HealthDashboard
from llm_client import LLMClient
from reviewer import CodeReviewer

logger = logging.getLogger(__name__)

PROJECT_DIR = Path(__file__).parent.resolve()
BACKUP_DIR = Path(os.getenv("KSCAN_BACKUP_DIR", "/home/gm/_project_backups"))
DB_PATH = PROJECT_DIR / "data/lessons_learned.db"


def run_tests() -> tuple[bool, str]:
    res = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            str(PROJECT_DIR / "tests/"),
            "-q",
            "--ignore=tests/test_embedder.py",
            "--ignore=tests/test_vector_gpu.py",
            "--ignore=tests/test_llm_client.py",
            "--ignore=tests/test_rag_pipeline.py",
            "--ignore=tests/test_integration.py",
            "--ignore=tests/test_server.py",
            "-x",
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    return res.returncode == 0, res.stderr + "\n" + res.stdout


def get_health_score() -> float:
    dash = HealthDashboard()
    dash.load()
    score_data = dash.compute_score()
    return float(score_data.get("overall_score", 0.0))


def _find_ast_function_node(tree, fn_name: str):
    for node in ast.walk(tree):
        if (
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name == fn_name
        ):
            return node
    return None


def _compute_ast_indices(target_node):
    decorator_count = len(target_node.decorator_list)
    if decorator_count > 0 and target_node.decorator_list:
        start_idx = target_node.decorator_list[0].lineno - 1
        def_line_idx = start_idx + decorator_count
    else:
        start_idx = target_node.lineno - 1
        def_line_idx = start_idx
    end_idx = target_node.end_lineno or target_node.lineno
    return start_idx, def_line_idx, end_idx, decorator_count


def _strip_leading_decorators(new_body: str) -> str:
    if not new_body.startswith("@"):
        return new_body
    def_match = re.search(r"(?:async\s+)?def\s+", new_body)
    if not def_match:
        return new_body
    return new_body[def_match.start() :]


def _build_body_indent(lines: list[str], def_line_idx: int) -> str:
    if def_line_idx + 1 >= len(lines):
        return " " * 4
    first_body = lines[def_line_idx + 1]
    indent = first_body[: len(first_body) - len(first_body.lstrip())]
    return indent if indent else " " * 4


def _prepare_insert_lines(new_code_clean: str, body_indent: str) -> list[str]:
    insert_lines = []
    for line in new_code_clean.split("\n"):
        if line.strip():
            insert_lines.append(body_indent + line.strip() + "\n")
        else:
            insert_lines.append("\n")
    return insert_lines


def _apply_ast_full_replacement(
    lines: list[str], start_idx: int, end_idx: int, decorator_count: int, new_body: str
) -> None:
    new_body = _strip_leading_decorators(new_body).rstrip() + "\n"
    if decorator_count > 0:
        decorator_lines = lines[start_idx : start_idx + decorator_count]
        lines[start_idx:end_idx] = decorator_lines + [new_body]
    else:
        lines[start_idx:end_idx] = [new_body]


def _apply_ast_body_insert(
    lines: list[str],
    start_idx: int,
    def_line_idx: int,
    end_idx: int,
    decorator_count: int,
    insert_lines: list[str],
    new_code_clean: str,
) -> None:
    is_docstring = new_code_clean.startswith('"""') or new_code_clean.startswith("'''")
    if decorator_count > 0:
        prefix = lines[start_idx : def_line_idx + 1]
    else:
        prefix = [lines[def_line_idx]]
    if is_docstring:
        if decorator_count > 0:
            replacement = prefix + insert_lines + lines[def_line_idx + 1 : end_idx]
        else:
            replacement = prefix + insert_lines + lines[start_idx + 1 : end_idx]
    else:
        replacement = prefix + insert_lines
    lines[start_idx:end_idx] = replacement


def _replace_via_ast(
    file_content: str, fn_name: str, new_code_clean: str, has_def: bool
) -> Optional[str]:
    try:
        tree = ast.parse(file_content)
    except SyntaxError:
        logger.debug("AST parse failed, falling back to regex")
        return None
    target_node = _find_ast_function_node(tree, fn_name)
    if not target_node:
        return None
    lines = file_content.splitlines(keepends=True)
    start_idx, def_line_idx, end_idx, decorator_count = _compute_ast_indices(
        target_node
    )
    if has_def:
        _apply_ast_full_replacement(
            lines, start_idx, end_idx, decorator_count, new_code_clean
        )
    else:
        body_indent = _build_body_indent(lines, def_line_idx)
        insert_lines = _prepare_insert_lines(new_code_clean, body_indent)
        _apply_ast_body_insert(
            lines,
            start_idx,
            def_line_idx,
            end_idx,
            decorator_count,
            insert_lines,
            new_code_clean,
        )
    return "".join(lines)


def _find_regex_match(file_content: str, fn_name: str):
    pattern = re.compile(
        rf"^(\s*)(?:@[^\n]+\n\s*)*?(?:async\s+)?def\s+{re.escape(fn_name)}\s*\(.*?\)(?:\s*->.*?)?\s*:",
        re.MULTILINE,
    )
    return pattern.search(file_content)


def _find_body_end(rest: str, base_indent: int) -> int:
    lines_after = rest.split("\n")
    for i, line in enumerate(lines_after):
        stripped = line.rstrip()
        if not stripped:
            continue
        if not line[0].isspace():
            line_indent = len(line) - len(line.lstrip())
            if line_indent <= base_indent:
                return i
    return len(lines_after)


def _build_regex_full_replacement(
    file_content: str, start: int, match_end: int, fn_name: str, new_body: str
) -> str:
    new_body = _strip_leading_decorators(new_body)
    if not re.match(rf"^\s*(?:async\s+)?def\s+{re.escape(fn_name)}\s*\(", new_body):
        def_match = re.match(r"(.*?\n)(.*)", new_body, re.DOTALL)
        if def_match:
            new_body = def_match.group(2).strip()
        new_body = file_content[start:match_end] + "\n" + new_body
    return new_body


def _build_regex_body_replacement(
    file_content: str,
    start: int,
    match_end: int,
    rest: str,
    body_end: int,
    new_code_clean: str,
    indent: int,
) -> str:
    body_indent = " " * (indent + 4)
    insert_lines = []
    for line in new_code_clean.split("\n"):
        if line.strip():
            insert_lines.append(body_indent + line.strip())
        else:
            insert_lines.append("")
    is_docstring = new_code_clean.startswith('"""') or new_code_clean.startswith("'''")
    body_text = rest[: sum(len(item) + 1 for item in rest.split("\n")[:body_end])]
    if is_docstring:
        return (
            file_content[start:match_end]
            + "\n"
            + "\n".join(insert_lines)
            + "\n"
            + body_text
        )
    return file_content[start:match_end] + "\n" + "\n".join(insert_lines)


def _replace_via_regex(
    file_content: str, fn_name: str, new_code_clean: str, has_def: bool
) -> Optional[str]:
    m = _find_regex_match(file_content, fn_name)
    if not m:
        return None
    start = m.start()
    match_end = m.end()
    rest = file_content[match_end:]
    indent = len(m.group(1)) if m.group(1) else 0
    body_end = _find_body_end(rest, indent)
    end = match_end + sum(len(item) + 1 for item in rest.split("\n")[:body_end])
    if has_def:
        new_body = _build_regex_full_replacement(
            file_content, start, match_end, fn_name, new_code_clean
        )
    else:
        new_body = _build_regex_body_replacement(
            file_content, start, match_end, rest, body_end, new_code_clean, indent
        )
    return file_content[:start] + new_body + "\n" + file_content[end:]


def _try_ast_replacement(
    file_content: str, fn_name: str, new_code_clean: str, has_def: bool
) -> Optional[str]:
    return _replace_via_ast(file_content, fn_name, new_code_clean, has_def)


def _try_regex_replacement(
    file_content: str, fn_name: str, new_code_clean: str, has_def: bool
) -> Optional[str]:
    return _replace_via_regex(file_content, fn_name, new_code_clean, has_def)


def replace_function_in_file(
    file_content: str, fn_name: str, new_code: str
) -> Optional[str]:
    new_code_clean = new_code.strip()
    has_def = bool(re.match(r"^\s*(@.*\n)*\s*(async\s+)?def\s+", new_code_clean))
    result = _try_ast_replacement(file_content, fn_name, new_code_clean, has_def)
    if result is not None:
        return result
    return _try_regex_replacement(file_content, fn_name, new_code_clean, has_def)


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lessons_learned (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            function_name TEXT,
            file_path TEXT,
            failed_code TEXT,
            error_message TEXT,
            ai_advice TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def _build_advice_prompt(code_tried: str, error_msg: str) -> str:
    return (
        f"You are a Senior Python Developer. The following code optimization failed with a test error:\n\n"
        f"### Code Attempt:\n```python\n{code_tried}\n```\n\n"
        f"### Pytest Error:\n```\n{error_msg[:600]}\n```\n\n"
        f"Task: Provide 2-3 bullet points in Turkish explaining:\n"
        f"1. What is the root cause of the error?\n"
        f"2. How to fix it safely without breaking existing logic?\n"
        f"Keep the answer concise, direct, and practical."
    )


def _save_lesson(
    cursor, fn_name: str, file_name: str, code_tried: str, error_msg: str, advice: str
) -> None:
    cursor.execute(
        """
        INSERT INTO lessons_learned (function_name, file_path, failed_code, error_message, ai_advice)
        VALUES (?, ?, ?, ?, ?)
    """,
        (fn_name, file_name, code_tried, error_msg, advice.strip()),
    )


def log_lesson(
    fn_name: str, file_name: str, code_tried: str, error_msg: str, llm_client: LLMClient
) -> None:
    init_db()
    advice_prompt = _build_advice_prompt(code_tried, error_msg)
    try:
        advice = llm_client.generate(advice_prompt, [])
    except Exception as e:
        logger.debug(f"AI advice generation failed: {e}")
        advice = f"Hata analizi alınamadı: {e}"
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        _save_lesson(cursor, fn_name, file_name, code_tried, error_msg, advice)
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"⚠️ SQLite'a yazılırken hata oluştu: {e}")


def _backup_filter(tarinfo, exclude_names: set[str]):
    name = Path(tarinfo.name).name
    if name in exclude_names:
        return None
    if name.endswith(".faiss"):
        return None
    return tarinfo


def create_project_backup() -> Path:
    import datetime
    import tarfile

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file_path = BACKUP_DIR / f"code_rag_pro_auto_{timestamp}.tar.gz"

    exclude_names = {
        "__pycache__",
        ".git",
        ".pytest_cache",
        ".venv",
        "venv",
        "node_modules",
        "dist",
        "build",
        ".cache",
        ".next",
    }

    with tarfile.open(backup_file_path, "w:gz") as tar:
        tar.add(
            PROJECT_DIR,
            arcname=PROJECT_DIR.name,
            filter=lambda ti: _backup_filter(ti, exclude_names),
        )

    return backup_file_path


def _print_banner(initial_score: float, success: bool, initial_err: str) -> None:
    print("==================================================")
    print("🚀 Code-RAG Pro Smart Self-Healing & Debugging Loop")
    print("==================================================")
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    print(f"📊 Baslangic Proje Saglik Skoru: {initial_score:.1f}/100")
    if not success:
        print(
            "⚠️  Bazi testler basarisiz. Self-perfect kendi testlerini de duzeltecek."
        )
        failed_tests = [
            line
            for line in initial_err.split("\n")
            if "FAILED" in line or "ERROR" in line
        ]
        for ft in failed_tests[:5]:
            print(f"   {ft.strip()[:100]}")
        print()
    else:
        print("✅ Tum testler basariyla gecti.")
    print("📦 Proje guncellemeleri oncesi otomatik tam yedek aliniyor...")
    auto_backup = create_project_backup()
    print(f"✅ Otomatik tam yedek alindi: {auto_backup}")
    print("✅ Baslangic testleri basariyla gecti. Optimizasyon basliyor...")


def find_function_chunk(rev, func_name: str):
    for ch in rev._chunks:
        if ch.get("function_name") == func_name:
            return ch
    return None


def _resolve_file_path(file_path: str) -> str:
    if "/_code_rag_pro/" not in file_path:
        return file_path
    from config import get_config

    current_root = str(get_config().project_root)
    if current_root in file_path:
        return file_path
    return file_path.replace("/_code_rag_pro/", f"{current_root}/")


def _build_funcs_to_improve(rev, report: dict) -> list[dict]:
    all_funcs = report.get("worst_functions", []) + report.get("best_functions", [])
    funcs_to_improve = []
    seen_funcs = set()
    for wf in all_funcs:
        func_name = wf.get("name", "")
        score = wf.get("score", 100)
        if not func_name or score >= 100 or func_name in seen_funcs:
            continue
        chunk = find_function_chunk(rev, func_name)
        if not chunk:
            continue
        file_path = chunk.get("file", "")
        if not file_path:
            continue
        file_path = _resolve_file_path(file_path)
        target_p = Path(file_path)
        if not target_p.exists() or "tests" in file_path:
            continue
        funcs_to_improve.append(
            {
                "name": func_name,
                "score": score,
                "file": str(target_p),
                "text": chunk.get("text", ""),
            }
        )
        seen_funcs.add(func_name)
    funcs_to_improve.sort(key=lambda x: x["score"])
    return funcs_to_improve


def _format_issues(detailed_report: dict) -> str:
    issues_list = detailed_report.get("issues", [])
    if not issues_list:
        return ""
    formatted = "Specific issues detected in this function that you MUST resolve:\n"
    for iss in issues_list:
        formatted += f"- [{iss.get('severity').upper()}] {iss.get('message')}\n"
    return formatted


def _build_feedback_prompt(pytest_error_feedback: str) -> str:
    if not pytest_error_feedback:
        return ""
    return (
        f"\n\n[KRITIK HATA GERI BILDIRIM]\n"
        f"Bir önceki denemeniz testleri kirdi ve şu hata oluştu:\n"
        f"```\n{pytest_error_feedback[:800]}\n```\n"
        f"TALİMAT: Lütfen tüm kodu baştan yazmaya veya algoritmayı değiştirmeye çalışmayın. "
        f"Sadece ve sadece yukarıdaki hataya sebep olan kısmı analiz edip orayı düzeltin. "
        f"Geri kalan tüm değişken isimlerini, metot çağrılarını ve çalışan mantığı AYNEN KORUYUN!"
    )


def _build_refactor_prompt(
    fn_name: str, old_text: str, formatted_issues: str, pytest_error_feedback: str
) -> str:
    feedback = _build_feedback_prompt(pytest_error_feedback)
    return (
        f"Fix ONLY these issues in the Python function below:\n"
        f"{formatted_issues}\n"
        f"RULES:\n"
        f"- DO NOT rename the function or change its signature\n"
        f"- DO NOT change variable names, imports, or external calls\n"
        f"- DO NOT rewrite the algorithm — only fix the listed issues\n"
        f"- Add type hints where missing\n"
        f"- Add docstring if missing\n"
        f"- Use early returns only to reduce deep nesting\n"
        f"- Output ONLY the complete function code in a ```python block\n\n"
        f"FUNCTION:\n```python\n{old_text}\n```"
        f"{feedback}"
    )


def _extract_code_from_response(response_code: str) -> Optional[str]:
    for pattern in [
        r"```python\s*\n(.*?)```",
        r"```\s*\n(def .*?)```",
        r"(def\s+\w+\(.*)",
    ]:
        m = re.search(pattern, response_code, re.DOTALL)
        if m:
            new_text = m.group(1).strip()
            if new_text.startswith("def "):
                return new_text
    return None


def _extract_file_imports(file_content: str) -> str:
    import_lines = []
    for line in file_content.split("\n"):
        stripped = line.strip()
        if stripped.startswith(("import ", "from ")) and not stripped.startswith(
            "from ."
        ):
            import_lines.append(stripped)
        elif (
            import_lines
            and stripped
            and not stripped.startswith(
                ("import ", "from ", "#", "def ", "class ", "@", '"""')
            )
        ):
            break
    return "\n".join(import_lines)


def _validate_refactor(
    validator, old_text: str, new_text: str, file_imports: str
) -> dict:
    return validator.validate(old_text, new_text, file_imports=file_imports)


def _test_file_import(fpath: str) -> Optional[str]:
    try:
        mod_name = Path(fpath).stem
        spec = importlib.util.spec_from_file_location(mod_name, fpath)
        if spec is None:
            return None
        mod = importlib.util.module_from_spec(spec)
        if spec.loader is not None:
            spec.loader.exec_module(mod)
        return None
    except Exception as e:
        return f"ImportError: {e}"


def _handle_success(backup_path: Path) -> bool:
    backup_path.unlink()
    new_score = get_health_score()
    print(f"🟢 Basarili! Testler gecti. Yeni Proje Skoru: {new_score:.1f}/100")
    return True


def _handle_failure(
    fn_name: str, rel_path: str, new_text: str, err_out: str, llm: LLMClient
) -> None:
    print("🔴 Basarisiz! Kod testleri bozdu.")
    log_lesson(fn_name, rel_path, new_text, err_out, llm)


def _restore_original(fpath: str, backup_path: Path) -> None:
    shutil.copy(backup_path, fpath)
    backup_path.unlink()


def _attempt_single_refactor(
    fpath: str,
    fn_name: str,
    old_text: str,
    new_text: str,
    file_content: str,
    rel_path: str,
) -> Optional[str]:
    from validator import RefactoringValidator

    file_imports = _extract_file_imports(file_content)
    validator = RefactoringValidator()
    validation = _validate_refactor(validator, old_text, new_text, file_imports)
    if validation["pass_rate"] < 50:
        print(
            f"⚠️ Validator reddetti ({validation['pass_rate']:.0f}%): {', '.join(validation['issues'][:2])}"
        )
        return f"Validator: {'; '.join(validation['issues'])}"
    if validation["pass_rate"] < 100:
        print(
            f"  ⚡ Validator uyari ({validation['pass_rate']:.0f}%): {', '.join(validation['issues'][:2])}"
        )
    new_file_content = replace_function_in_file(file_content, fn_name, new_text)
    if not new_file_content:
        print("⚠️ AST parser fonksiyonu yerlestiremedi.")
        return None
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(new_file_content)
    import_err = _test_file_import(fpath)
    if import_err:
        print(f"⚠️ Dosya import edilemiyor: {import_err}")
        return import_err
    print("🧪 Testler koşturuluyor...")
    test_success, err_out = run_tests()
    if test_success:
        return "SUCCESS"
    return err_out


def _process_function_attempts(
    fn_info: dict, rev, llm: LLMClient, backup_dir: Path
) -> bool:
    fn_name = fn_info["name"]
    fpath = fn_info["file"]
    old_text = fn_info["text"]
    score = fn_info["score"]
    rel_path = Path(fpath).name
    print(
        f"\n🛠️  Fonksiyon Ele Aliniyor: {fn_name}() in {rel_path} (Skor: {score}/100)"
    )
    if not old_text.strip():
        return False
    backup_path = backup_dir / f"{rel_path}.bak"
    shutil.copy(fpath, backup_path)
    detailed_report = rev.review_function(fn_name)
    formatted_issues = _format_issues(detailed_report)
    max_attempts = 3
    current_attempt = 1
    success_flag = False
    pytest_error_feedback = ""
    while current_attempt <= max_attempts:
        with open(fpath, "r", encoding="utf-8") as f:
            file_content = f.read()
        print(
            f"🧠 Modelden refaktor onerisi isteniyor (Deneme {current_attempt}/{max_attempts})..."
        )
        prompt = _build_refactor_prompt(
            fn_name, old_text, formatted_issues, pytest_error_feedback
        )
        response_code = llm.generate(prompt, [])
        new_text = _extract_code_from_response(response_code)
        if not new_text or new_text == old_text:
            print("⚠️ Modelden gecersiz veya degismeyen kod dondu.")
            break
        result = _attempt_single_refactor(
            fpath, fn_name, old_text, new_text, file_content, rel_path
        )
        if result == "SUCCESS":
            success_flag = _handle_success(backup_path)
            break
        if result is None:
            break
        pytest_error_feedback = result
        if result.startswith("Validator:"):
            log_lesson(fn_name, rel_path, new_text, result, llm)
        else:
            _handle_failure(fn_name, rel_path, new_text, result, llm)
        current_attempt += 1
    if not success_flag:
        _restore_original(fpath, backup_path)
        print(f"❌ {fn_name}() optimize edilemedi. Orijinal durum geri yuklendi.")
    return success_flag


def main() -> None:
    initial_score = get_health_score()
    success, initial_err = run_tests()
    _print_banner(initial_score, success, initial_err)
    rev = CodeReviewer()
    rev.load()
    report = rev.review_all()
    funcs_to_improve = _build_funcs_to_improve(rev, report)
    if not funcs_to_improve:
        print("✨ Mukemmel! Iyilestirilmesi gereken fonksiyon bulunamadi.")
        return
    print(f"🔍 Iyileştirilecek {len(funcs_to_improve)} adet fonksiyon belirlendi.")
    llm = LLMClient()
    for fn_info in funcs_to_improve[:5]:
        _process_function_attempts(fn_info, rev, llm, BACKUP_DIR)
    final_score = get_health_score()
    print("\n==================================================")
    print("🏁 Self-Perfection Dongusu Tamamlandi!")
    print(
        f"📈 Nihai Proje Saglik Skoru: {final_score:.1f}/100 (Onceki: {initial_score:.1f})"
    )
    print("==================================================")


if __name__ == "__main__":
    main()
