"""
gh_manager.repos — GitHub repository operations
"""

from .session import SessionContext
from github.GithubException import GithubException

def create_repo(repo_name, private=True, description="Created via gh_manager"):
    ctx = SessionContext()
    org = ctx.get_org()

    try:
        repo = org.create_repo(
            name=repo_name,
            private=private,
            description=description,
            auto_init=True
        )
        print(f"✅ Created repo: {repo.full_name}")
        return repo
    except GithubException as e:
        if e.status == 422 and "name already exists" in str(e):
            print(f"ℹ️ Repo '{repo_name}' already exists. Skipping.")
        else:
            raise
