"""
gh_manager.cli — Typer-based CLI for repo and git operations
"""

import typer
from gh_manager.repos import create_repo
from gh_manager.local_git import init_repo, set_remote, add_and_commit, push

app = typer.Typer(help="gh_manager CLI - Automate GitHub & local git ops")

@app.command()
def create_repo_cmd(
    name: str,
    private: bool = typer.Option(True, "--private/--public"),
    desc: str = typer.Option("Created via gh_manager CLI", "--desc", help="Repo description")
):
    "Create a GitHub repo under the org"
    create_repo(name, private=private, description=desc)

@app.command()
def init_local(path: str, remote: str = typer.Option(None, "--remote", help="Optional remote URL")):
    "Init local git repo, optionally add remote"
    repo = init_repo(path)
    if remote:
        set_remote(repo, "origin", remote)

@app.command()
def commit_push(path: str, message: str = "Initial commit", branch: str = "main"):
    "Add all, commit, and push to origin"
    repo = init_repo(path)
    add_and_commit(repo, message)
    push(repo, branch)


@app.command()
def add_collab(repo: str, user: str, permission: str = "push"):
    "Add a collaborator to a repo"
    from gh_manager.collaborators import add_collaborator
    add_collaborator(repo, user, permission)

@app.command()
def add_team(name: str, repos: list[str] = typer.Option(None), permission: str = "push"):
    "Create a team and optionally link it to repos"
    from gh_manager.teams import create_team
    create_team(name, repo_names=repos, permission=permission)



@app.command()
def add_template(path: str, name: str, owner: str = "tavartar"):
    "Scaffold a basic repo layout: README, LICENSE, .gitignore"
    from gh_manager.templates import scaffold_repo
    scaffold_repo(path, name, owner)



@app.command()
def create_issue(repo: str, title: str, body: str = "", labels: str = "", assignees: str = ""):
    "Create a new GitHub issue in the given repo"
    from gh_manager.issues import create_issue
    label_list = [l.strip() for l in labels.split(",") if l.strip()]
    assignee_list = [a.strip() for a in assignees.split(",") if a.strip()]
    create_issue(repo, title, body=body, labels=label_list, assignees=assignee_list)

@app.command()
def list_issues(repo: str, state: str = "open"):
    "List issues in the repo (default: open)"
    from gh_manager.issues import list_issues
    list_issues(repo, state=state)



@app.command()
def import_issues(repo: str, csv_path: str):
    "Import issues from a CSV file (with title, body, labels, assignees)"
    from gh_manager.bulk_issues import import_issues_from_csv
    import_issues_from_csv(repo, csv_path)



@app.command()
def audit_repos():
    "Audit all repos in the org for README, LICENSE, CI etc."
    from gh_manager.audit import audit_repos
    audit_repos()



@app.command()
def run_api():
    "Run FastAPI REST server for gh_manager"
    import uvicorn
    uvicorn.run("gh_manager.api:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    app()
