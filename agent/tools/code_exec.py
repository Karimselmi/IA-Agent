import sys
from io import StringIO

# Dangerous keywords to block — CDC section 10 ethical constraints
BLOCKED = [
    "import os", "import subprocess", "import socket",
    "import shutil", "import requests", "open(",
    "__import__", "eval(", "compile(",
    "os.system", "os.popen", "subprocess.run",
]

def run_code(code: str) -> str:
    """
    Execute Python code safely.
    Blocks dangerous system calls per ethical constraints (CDC section 12).
    """
    # Security check
    for blocked in BLOCKED:
        if blocked in code:
            return (
                f"⚠️ Blocked: '{blocked}' is not allowed for security reasons. "
                f"Only pure Python calculations, encoding, and data processing are permitted."
            )

    old_stdout = sys.stdout
    sys.stdout = StringIO()
    try:
        exec(code, {"__builtins__": __builtins__})
        output = sys.stdout.getvalue()
        return output if output else "✅ Code executed successfully (no output)."
    except Exception as e:
        return f"❌ Error: {str(e)}"
    finally:
        sys.stdout = old_stdout