import os
from .git_tools import git_commit  # Cross-tool import

def create_project_structure(commit_msg: str = "Initial structure"):
    folders = ["src", "data", "docs"]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    # Auto-commit if in git repo
    if os.path.exists(".git"):
        return git_commit(commit_msg)
    return f"✅ Created: {', '.join(folders)}"