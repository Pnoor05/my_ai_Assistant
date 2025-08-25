import os
import re
import subprocess
import time
from pathlib import Path
from typing import Optional, Dict, Any, List
import yaml
from dotenv import load_dotenv
import ast

# Load environment variables
load_dotenv()


class Assistant:
    def __init__(self, profile: str = "default"):
        """Initialize with security and context awareness"""
        self.context: Dict[str, Any] = {
            "project_root": self._validate_project_root(os.getenv("PROJECT_ROOT", ".")),
            "active_file": None,
            "git_root": self._find_git_root(),
            "recent_commands": [],
            "environment": self._get_safe_environment(),
            "permissions": self._load_permissions(profile),
            "git_root": self._find_git_root(),
            "tool_state": {}
        }
        print(f"⚙️ Temp space limit: {os.getenv('TMPFS_SIZE_MB', '50')}MB")

    # === Core Methods ===
    def handle_command(self, prompt: str) -> str:
        """Full tool routing with enhanced conditions + search handling"""
        try:
            # Search/Finder shortcut
            if prompt.startswith(("search for ", "find ")):
                query = prompt.split("for ", 1)[1] if "search for" in prompt else prompt.split("find ", 1)[1]
                if "http" in query:
                    response = self._web_search(query)
                else:
                    response = self._search_files(query)
                
                self.context["recent_commands"].append((prompt, response))
                return response

            # Security check
            if prompt.startswith("git push") and not self.context["permissions"]["git_push"]:
                response = "❌ Git push disabled (enable in config)"
                self.context["recent_commands"].append((prompt, response))
                return response

            # Command routing
            response = self._route_command(prompt)
            self.context["recent_commands"].append((prompt, response))
            return response

        except Exception as e:
            error_msg = f"❌ Command failed: {str(e)}"
            self.context["recent_commands"].append((prompt, error_msg))
            return error_msg


    # === Helper Methods ===
    def _route_command(self, prompt: str) -> str:
        """Internal command routing logic"""
        # File Operations
        if prompt.startswith(("read ", "open ")):
            path = prompt.split(maxsplit=1)[1].strip()
            return self._read_file(path)
            
        elif prompt.startswith(("find ", "search ")):
            return self._search_files(prompt)
            
        # Version Control
        elif prompt.startswith(("commit ", "git commit ")):
            return self._git_commit(prompt)
            
        # Project Management
        elif prompt.lower() in ("init project", "create project"):
            return self._create_project()
            
        # Default to LLM
        return self._llm_response(prompt)

    def _read_file(self, path: str) -> str:
        """Secure file reading"""
        full_path = Path(self.context["project_root"]) / path
        if not str(full_path).startswith(str(self.context["project_root"])):
            return "❌ Access denied"
        try:
            with open(full_path) as f:
                return f.read(5000)
        except Exception as e:
            return f"❌ File error: {str(e)}"

    # ... (other _ prefixed helper methods) ...

    # === Context Management ===
    def update_context(self, **kwargs):
        """Safely update context with validation"""
        for key, value in kwargs.items():
            if key == "project_root":
                self.context[key] = self._validate_project_root(value)
            self.context[key] = value

    # === Initialization Helpers ===
    def _validate_project_root(self, path: str) -> Path:
        """Ensure project root exists and is safe"""
        project_path = Path(path).resolve()
        if not project_path.exists():
            project_path.mkdir(parents=True, exist_ok=True)
        return project_path

    def _get_safe_environment(self) -> Dict[str, str]:
        """Filter sensitive env vars"""
        return {k:v for k,v in os.environ.items() 
               if not k.lower().startswith(('aws_', 'password'))}



    def __repr__(self) -> str:
        return f"<Assistant root='{self.context['project_root']}'>"
    

    def _find_git_root(self):  # <- Properly indented inside class
        """Locate Git repository root"""
        try:
            result = subprocess.run(
                ["git", "rev-parse", "--show-toplevel"],
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()  # <- Correct indentation
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None  # <- Also indented correctly
        
    def _load_permissions(self, profile: str = "default") -> dict:
        """Load permissions from YAML config"""
        try:
            import yaml
            with open("configs/permissions.yaml") as f:
                return yaml.safe_load(f).get(profile, {})
        except FileNotFoundError:
            return {
                "file_write": True,
                "git_push": False,
                "system_cmds": False,
                "web_access": False
        }


    def _search_files(self, query: str) -> str:
        """Search for files in project"""
        try:
            from tools.file_ops import find_in_project
            results = find_in_project(query, str(self.context["project_root"]))
            return "\n".join(results[:5]) if results else "No matching files found"
        except ImportError:
            return "File search functionality not available"

    def _web_search(self, query: str) -> str:
        """Perform web search"""
        try:
            from tools.web_search import web_search
            return web_search(query)
        except ImportError:
            return "Web search functionality not available"
    
    
        