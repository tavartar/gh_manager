"""
gh_manager.collaborators — Manage collaborators in repos
"""

from .session import SessionContext
from github.GithubException import GithubException

def add_collaborator(repo_name, username, permission="push"):
    ctx = SessionContext()
    org = ctx.get_org()
    repo = org.get_repo(repo_name)

    try:
        repo.add_to_collaborators(username, permission=permission)
        print(f"✅ Added {username} to {repo_name} with {permission} permission.")
    except GithubException as e:
        print(f"❌ Error adding collaborator: {e}")
