"""
gh_manager.api — FastAPI app exposing GitHub org info and mutations
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .session import SessionContext

app = FastAPI()
ctx = SessionContext()


@app.get("/repos")
def list_repos():
    org = ctx.get_org()
    return [{"name": r.name, "private": r.private, "url": r.html_url} for r in org.get_repos()]


@app.get("/repos/{repo_name}/issues")
def list_repo_issues(repo_name: str):
    org = ctx.get_org()
    repo = org.get_repo(repo_name)
    return [{"id": i.number, "title": i.title, "state": i.state} for i in repo.get_issues()]


# ---------- Repo Management ----------

class RepoCreateRequest(BaseModel):
    name: str
    private: bool = False
    description: str = ""

@app.post("/repos")
def create_repo(req: RepoCreateRequest):
    org = ctx.get_org()
    try:
        repo = org.create_repo(name=req.name, private=req.private, description=req.description)
        return {"status": "created", "url": repo.html_url}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/repos/{repo_name}")
def delete_repo(repo_name: str):
    org = ctx.get_org()
    try:
        repo = org.get_repo(repo_name)
        repo.delete()
        return {"status": "deleted", "name": repo_name}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


# ---------- Issue Management ----------

class IssueCreateRequest(BaseModel):
    title: str
    body: str = ""

@app.post("/repos/{repo_name}/issues")
def create_issue(repo_name: str, req: IssueCreateRequest):
    org = ctx.get_org()
    repo = org.get_repo(repo_name)
    issue = repo.create_issue(title=req.title, body=req.body)
    return {"id": issue.number, "url": issue.html_url, "state": issue.state}


@app.delete("/repos/{repo_name}/issues/{issue_number}")
def close_issue(repo_name: str, issue_number: int):
    org = ctx.get_org()
    repo = org.get_repo(repo_name)
    issue = repo.get_issue(number=issue_number)
    issue.edit(state="closed")
    return {"status": "closed", "issue": issue.number}

