import os
import uuid
from pathlib import Path
from typing import Literal

ALLOWED_EXTENSIONS = {
    'python': '.py',
    'markdown': '.md',
    'text': '.txt',
    'json': '.json'
}

def create_new_item(
    item_type: Literal['file', 'folder', 'module'],
    context: dict,
    name: str = None,
    item_kind: str = None
) -> str:
    """
    Creates project items with safety checks
    Args:
        item_type: Type to create (file/folder/module)
        context: Assistant context dict
        name: Optional custom name (default: random)
        item_kind: For files - python/markdown/text/json
    """
    base_dir = Path(context["project_root"])
    
    # Validate base directory
    if not base_dir.exists():
        return "❌ Project root doesn't exist"
    
    # Generate safe name
    safe_name = name or f"new_{item_type}_{uuid.uuid4().hex[:6]}"
    safe_name = "".join(c for c in safe_name if c.isalnum() or c in ('_', '-'))
    
    try:
        if item_type == 'folder':
            path = base_dir / safe_name
            path.mkdir(exist_ok=True)
            return f"✅ Created folder: {path.relative_to(base_dir)}"
            
        elif item_type == 'file':
            if not item_kind or item_kind not in ALLOWED_EXTENSIONS:
                return f"❌ Specify file type: {list(ALLOWED_EXTENSIONS.keys())}"
                
            ext = ALLOWED_EXTENSIONS[item_kind]
            path = base_dir / f"{safe_name}{ext}"
            path.touch()
            return f"✅ Created file: {path.relative_to(base_dir)}"
            
        elif item_type == 'module':
            path = base_dir / safe_name
            path.mkdir(exist_ok=True)
            (path / "__init__.py").touch()
            return f"✅ Created Python module: {path.relative_to(base_dir)}"
            
    except Exception as e:
        return f"❌ Creation failed: {str(e)}"