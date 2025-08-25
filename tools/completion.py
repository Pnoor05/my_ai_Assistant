import jedi  # pip install jedi
from typing import List
def suggest_completions(code: str, line: int, column: int) -> List[str]:
    """Jedi-based completion like VS Code"""
    script = jedi.Script(code=code, line=line, column=column)
    return [c.complete for c in script.complete()]