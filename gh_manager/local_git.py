"""
gh_manager.local_git — Local Git operations using GitPython
"""

import os
from git import Repo, GitCommandError

def init_repo(path: str):
    if (Path(path) / ".git").exists():
        print(f"ℹ️ Git repo already exists at {path}")
        repo = Repo(path)
    else:
        repo = Repo.init(path)
        print(f"✅ Initialized new git repo at {path}")
    return repo

def set_remote(repo, name: str, url: str):
    try:
        if name in repo.remotes:
            remote = repo.remotes[name]
            remote.set_url(url)
            print(f"🔁 Updated remote '{name}' to: {url}")
        else:
            repo.create_remote(name, url)
            print(f"✅ Added remote '{name}': {url}")
    except GitCommandError as e:
        print(f"❌ Remote setup error: {e}")

def add_and_commit(repo, message: str):
    try:
        repo.git.add(A=True)
        if repo.is_dirty():
            repo.index.commit(message)
            print(f"✅ Commit successful: {message}")
        else:
            print("ℹ️ Nothing to commit")
    except Exception as e:
        print(f"❌ Commit failed: {e}")

def push(repo, branch: str = "main"):
    try:
        origin = repo.remote("origin")
        origin.push(refspec=f"{branch}:{branch}", set_upstream=True)
        print(f"✅ Pushed to origin/{branch}")
    except GitCommandError as e:
        print(f"❌ Push failed: {e}")
