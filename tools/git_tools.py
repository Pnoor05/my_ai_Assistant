import subprocess

def git_commit(message):
    try:
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", message], check=True)
        return "✅ Changes committed"
    except subprocess.CalledProcessError as e:
        return f"❌ Git error: {str(e)}"