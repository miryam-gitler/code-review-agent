import subprocess
from pathlib import Path

def read_code_file(file_path: str) -> str:
    """Reads the contents of a local source code file."""
    path = Path(file_path)
    if not path.exists():
        return f"Error: File '{file_path}' does not exist."
    try:
        return path.read_text(encoding="utf-8")
    except Exception as e:
        return f"Error reading file: {e}"

def compile_check_c(file_path: str) -> str:
    """Runs gcc syntax check with warnings (-Wall -Wextra) on a C file without producing a binary."""
    path = Path(file_path)
    if not path.exists():
        return f"Error: File '{file_path}' does not exist."
    try:
        result = subprocess.run(
            ["gcc", "-Wall", "-Wextra", "-fsyntax-only", str(path)],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0 and not result.stderr:
            return "Compilation check passed with 0 errors and 0 warnings."
        return f"Exit code: {result.returncode}\nCompiler output:\n{result.stderr}"
    except Exception as e:
        return f"Error running gcc: {e}"

def compile_check_ts(file_path: str) -> str:
    """Runs tsc type/syntax check (--noEmit) on a TypeScript (.ts/.tsx) file."""
    path = Path(file_path)
    if not path.exists():
        return f"Error: File '{file_path}' does not exist."
    try:
        result = subprocess.run(
            ["tsc", "--noEmit", "--skipLibCheck", "--jsx", "react-jsx", str(path)],
            capture_output=True,
            text=True,
            timeout=15
        )
        output = (result.stdout + result.stderr).strip()
        if result.returncode == 0 and not output:
            return "TypeScript check passed with 0 errors."
        return f"Exit code: {result.returncode}\nCompiler output:\n{output}"
    except Exception as e:
        return f"Error running tsc: {e}"

def save_report(filename: str, content: str) -> str:
    """Saves the final code review report to a Markdown file."""
    try:
        Path(filename).write_text(content, encoding="utf-8")
        return f"Report successfully saved to '{filename}'."
    except Exception as e:
        return f"Error saving report: {e}"
