import sys
from io import StringIO

def run_code(code: str) -> str:
    old_stdout = sys.stdout
    sys.stdout = StringIO()
    try:
        exec(code, {"__builtins__": __builtins__})
        output = sys.stdout.getvalue()
        return output if output else "Code executed successfully (no output)."
    except Exception as e:
        return f"Error: {str(e)}"
    finally:
        sys.stdout = old_stdout