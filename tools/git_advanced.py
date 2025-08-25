import subprocess
from typing import Optional, List

GIT_WHITELIST = [
    'status', 'log', 'diff',
    'add', 'commit', 'pull',
    'push', 'branch', 'checkout'
]

def git_cmd(command: str) -> str:
    """Execute whitelisted git commands"""
    cmd_parts = command.strip().split()
    if not cmd_parts or cmd_parts[0] != 'git':
        cmd_parts.insert(0, 'git')
    
    # Security check
    if len(cmd_parts) > 1 and cmd_parts[1] not in GIT_WHITELIST:
        return f"❌ Blocked git command: {cmd_parts[1]}"
    
    try:
        result = subprocess.run(
            cmd_parts,
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout if result.returncode == 0 else f"❌ Git error: {result.stderr}"
    except Exception as e:
        return f"❌ Execution failed: {str(e)}"

def git_visual_diff() -> List[str]:
    """Get formatted diff output"""
    result = git_cmd("git diff --color-words")
    return result.splitlines()[:100]  # Limit output