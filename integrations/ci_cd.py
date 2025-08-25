import os
from github import Github
from core.exceptions import AssistantError  # Add this import

class GitHubActions:
    def __init__(self):
        self.token = os.getenv("GITHUB_TOKEN")
        self.gh = Github(self.token) if self.token else None

    def trigger_review(self, pr_number: int):
        if not self.gh:
            raise AssistantError("GitHub integration disabled")
        
        repo = self.gh.get_repo(os.getenv("GITHUB_REPO"))
        pr = repo.get_pull(pr_number)
        
        pr.create_issue_comment(
            "🤖 AI Assistant review started...\n"
            "Running code analysis..."
        )
        return f"Triggered review for PR #{pr_number}"