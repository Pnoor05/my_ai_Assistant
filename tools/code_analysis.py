import ast
from typing import Dict, List

def analyze_code(code: str) -> Dict:
    """Deep code analysis like DeepSeek Coder"""
    tree = ast.parse(code)
    
    analysis = {
        "functions": [],
        "classes": [],
        "variables": [],
        "complexity": 0,
        "dependencies": set()
    }

    # Recursive analysis
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            analysis["functions"].append({
                "name": node.name,
                "args": [a.arg for a in node.args.args],
                "lines": node.end_lineno - node.lineno
            })
        elif isinstance(node, ast.ClassDef):
            analysis["classes"].append(node.name)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            analysis["variables"].append(node.id)
        elif isinstance(node, ast.Import) or isinstance(node, ast.ImportFrom):
            for n in node.names:
                analysis["dependencies"].add(n.name.split('.')[0])

    # Calculate complexity (simplified)
    analysis["complexity"] = len(analysis["functions"]) * 2 + len(analysis["classes"]) * 3
    return analysis