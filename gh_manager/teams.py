"""
gh_manager.teams — Manage org teams
"""

from .session import SessionContext
from github.GithubException import GithubException

def create_team(name, repo_names=None, permission="push"):
    ctx = SessionContext()
    org = ctx.get_org()

    try:
        team = org.create_team(name)
        print(f"✅ Created team: {name}")
        if repo_names:
            for r in repo_names:
                repo = org.get_repo(r)
                team.add_to_repos(repo)
                team.set_repo_permission(repo, permission)
                print(f"🔗 Linked team '{name}' to repo '{r}' with {permission} access.")
    except GithubException as e:
        print(f"❌ Error managing team: {e}")
