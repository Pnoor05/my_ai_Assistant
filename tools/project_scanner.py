import os
from typing import Dict
import pygments
from pygments.lexers import get_lexer_for_filename

def scan_project(path: str) -> Dict:
    """Generate project map like Bolt AI"""
    structure = {"files": [], "lang_stats": {}}
    
    for root, _, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)
            try:
                lexer = get_lexer_for_filename(filepath)
                lang = lexer.name
                structure["lang_stats"][lang] = structure["lang_stats"].get(lang, 0) + 1
                structure["files"].append({
                    "path": filepath,
                    "language": lang,
                    "size": os.path.getsize(filepath)
                })
            except:
                continue
    
    return structure