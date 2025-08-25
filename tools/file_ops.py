import os
from pathlib import Path
from typing import Optional
import time
from core.assistant import assistant  # For context awareness

def read_file_safe(
    path: str, 
    base_dir: Optional[str] = None,
    max_size: int = 5000,
    allowed_extensions: list = ['.py', '.md', '.txt']
) -> str:
    """
    Enhanced secure file reader with:
    - Context-aware base directory
    - File extension whitelisting
    - Size limits
    - Absolute path verification
    """
    
    # Get base_dir from context if not provided
    if base_dir is None:
        base_dir = getattr(assistant, 'context', {}).get('project_root', 'C:/my-project')
    
    # Convert to Path objects for safer manipulation
    base_path = Path(base_dir).resolve()
    requested_path = (base_path / path).resolve()

    # Security checks
    if not str(requested_path).startswith(str(base_path)):
        return "❌ Access denied: Path traversal attempt"
    
    if requested_path.suffix.lower() not in allowed_extensions:
        return f"❌ Blocked file type: {requested_path.suffix}"
    
    if requested_path.stat().st_size > max_size * 2:  # Check before reading
        return f"❌ File too large ({requested_path.stat().st_size} > {max_size} bytes allowed)"

    try:
        with open(requested_path, 'r', encoding='utf-8') as f:
            content = f.read(max_size)
            
            # Store in context if it's a code file
            if requested_path.suffix == '.py':
                assistant.context.setdefault('recent_files', {})[str(requested_path)] = {
                    'content': content,
                    'last_accessed': time.time()
                }
            
            return content
            
    except UnicodeDecodeError:
        return "❌ Binary file detected (not readable)"
    except Exception as e:
        return f"❌ Error: {str(e)}"


# Additional utility functions
def get_file_metadata(path: str) -> dict:
    """Get safe file metadata"""
    try:
        p = Path(path)
        return {
            'path': str(p.resolve()),
            'size': p.stat().st_size,
            'modified': p.stat().st_mtime,
            'type': 'dir' if p.is_dir() else 'file'
        }
    except Exception as e:
        return {'error': str(e)}


def find_in_project(query: str, root: str = None) -> list:
    """Secure file search"""
    if root is None:
        root = getattr(assistant, 'context', {}).get('project_root', '.')
    
    results = []
    for path in Path(root).rglob('*'):
        try:
            if query in path.name:
                results.append(str(path.relative_to(root)))
        except:
            continue
    return results[:50]  # Limit results