from fastapi import APIRouter
from pathlib import Path
import subprocess

router = APIRouter()

@router.get("/health")
async def project_health():
    return {
        "git": {
            "status": subprocess.getoutput("git status --short"),
            "branch": subprocess.getoutput("git branch --show-current")
        },
        "files": {
            "count": len(list(Path(".").rglob("*"))),
            "largest": max(
                (
                    (f.stat().st_size, str(f))
                    for f in Path(".").rglob("*")
                    if f.is_file()
                ),
                default=(0, None)
            )
        },
        "dependencies": _get_dependencies()
    }

def _get_dependencies():
    try:
        reqs = subprocess.check_output(["pip", "freeze"]).decode()
        return len(reqs.splitlines())
    except:
        return "Unknown"