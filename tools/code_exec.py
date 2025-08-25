import ast
import time
import docker
from docker.errors import DockerException, NotFound, ImageNotFound
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()  # Looks for .env automatically

# Configuration - falls back to 50 if .env missing
TMPFS_SIZE = int(os.getenv('TMPFS_SIZE_MB', '50')) * 1_000_000
ALLOWED_IMPORTS = {'math', 'datetime', 'json'}  # Your existing config
# Security Configuration
ALLOWED_IMPORTS = {
    'math', 'datetime', 'json', 
    'random', 'statistics', 'collections',
    're', 'itertools'  # Added common safe modules
}

SAFE_BUILTINS = {'print', 'range', 'len', 'str', 'int', 'float', 'list', 'dict'}
DOCKER_IMAGE = "python:3.9-slim"
MAX_RETRIES = 2

def execute_python_safely(code, timeout=15, project_volume=None):
    """Execute code with Docker sandboxing and project-specific access"""
    # Input sanitization
    code = code.strip().replace('\n', '; ')
    if not code:
        return "❌ Empty code"

    # Volume configuration
    volumes = {
        '/tmp': {'mode': 'rw,tmpfs', 'tmpfs_size': 10000000}  # 10MB temp space
    }
    if project_volume:
        volumes[project_volume] = {'bind': '/project', 'mode': 'ro'}

    client = None
    container = None
    
    for attempt in range(MAX_RETRIES):
        try:
            client = docker.from_env()
            
            # Verify Docker image
            try:
                client.images.get(DOCKER_IMAGE)
            except ImageNotFound:
                if attempt == 0:
                    print("⏳ Pulling Docker image...")
                    client.images.pull(DOCKER_IMAGE)
                    continue
                return f"❌ Docker image {DOCKER_IMAGE} unavailable"

            # AST Validation
            try:
                tree = ast.parse(code)
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for n in node.names:
                            if n.name.split('.')[0] not in ALLOWED_IMPORTS:
                                return blocked_import_message(n.name)
                    elif isinstance(node, ast.Attribute) and 'write' in node.attr:
                        return "❌ File write operations blocked"
            except SyntaxError as e:
                return f"❌ Syntax error: {str(e)}"

            # Container execution
            container = client.containers.run(
                DOCKER_IMAGE,
                ["python", "-c", code],
                mem_limit='512m',
                cpu_period=100000,
                network_mode='none',
                read_only=True,
                volumes=volumes,
                remove=False,
                detach=True
            )

            # Result handling
            exit_status = container.wait(timeout=timeout)
            logs = container.logs().decode().strip()
            
            if exit_status["StatusCode"] == 0:
                return logs or "✅ Code executed (no output)"
            return f"❌ Runtime error (code {exit_status['StatusCode']}): {logs}"
            
        except Exception as e:
            if attempt == MAX_RETRIES - 1:
                return f"❌ Execution failed: {str(e)}"
        finally:
            if container:
                try:
                    container.remove(force=True)
                except:
                    pass
            time.sleep(0.5)

    return "❌ Unknown error"

def blocked_import_message(module):
    """Generate helpful import error"""
    return (
        f"❌ Import blocked: {module}\n"
        f"Allowed modules: {', '.join(sorted(ALLOWED_IMPORTS))}\n"
        f"Need access? Update ALLOWED_IMPORTS in code_exec.py"
    )