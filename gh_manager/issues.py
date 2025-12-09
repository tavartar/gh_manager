"""
gh_manager.issues — Manage GitHub issues
"""

from .session import SessionContext
from github.GithubException import GithubException

def create_issue(repo_name, title, body="", labels=None, assignees=None):
    ctx = SessionContext()
    repo = ctx.get_org().get_repo(repo_name)

    try:
        issue = repo.create_issue(
            title=title,
            body=body,
            labels=labels or [],
            assignees=assignees or []
        )
        print(f"✅ Created issue #{issue.number}: {issue.title}")
    except GithubException as e:
        print(f"❌ Error creating issue: {e}")

def list_issues(repo_name, state="open"):
    ctx = SessionContext()
    repo = ctx.get_org().get_repo(repo_name)

    try:
        issues = repo.get_issues(state=state)
        print(f"Issues in {repo_name} ({state}):")
        for issue in issues:
            print(f" - #{issue.number}: {issue.title}")
    except GithubException as e:
        print(f"❌ Error listing issues: {e}")
