from .file_ops import read_file_safe
from .git_tools import git_commit
from .automation import create_project_structure
from .code_analysis import analyze_code
from .completion import suggest_completions
from .file_ops import read_file_safe, get_file_metadata, find_in_project
from .create_item import create_new_item
from .git_advanced import git_cmd, git_visual_diff
from .system import run_cmd

TOOL_REGISTRY = {
    # File Operations
    "read_file": read_file_safe,
    "file_search": find_in_project,
    "file_meta": get_file_metadata,
    
   # Project Management
    "create_item": create_new_item,
    
    # Version Control
    "git_cmd": git_cmd,
    "git_diff": git_visual_diff,
    
    # System
    "run_cmd": run_cmd,
    
    # Code Tools
    "analyze_code": analyze_code,
    "complete_code": suggest_completions,
    
    }


def get_tool(tool_name: str):
    """Safe tool access with error handling"""
    return TOOL_REGISTRY.get(tool_name, lambda: f"❌ Tool '{tool_name}' not found")