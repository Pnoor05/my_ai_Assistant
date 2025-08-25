import subprocess
import shlex

BLACKLISTED_CMDS = {
    'rm', 'format', 'shutdown',
    'reboot', 'del', 'mv'
}

def run_cmd(command: str, timeout: int = 5) -> str:
    """Execute system commands with protections"""
    try:
        # Parse and validate
        parts = shlex.split(command)
        if not parts:
            return "❌ Empty command"
            
        # Block dangerous commands
        if any(blocked in command.lower() for blocked in BLACKLISTED_CMDS):
            return "❌ Command blocked for safety"
            
        # Execute
        result = subprocess.run(
            parts,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            shell=False,
            universal_newlines=True
        )
        
        if result.returncode != 0:
            return f"❌ Error ({result.returncode}): {result.stderr[:500]}"
            
        return result.stdout[:2000]  # Limit output
        
    except subprocess.TimeoutExpired:
        return "⌛ Command timed out"
    except Exception as e:
        return f"❌ Execution failed: {str(e)}"