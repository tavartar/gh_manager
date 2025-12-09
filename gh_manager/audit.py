"""
gh_manager.audit — Repo compliance checker
"""

from .session import SessionContext

def audit_repos(required_files=None, check_ci=True):
    ctx = SessionContext()
    org = ctx.get_org()
    required_files = required_files or ["README.md", "LICENSE", ".gitignore"]

    print(f"🔍 Auditing repos in org: {org.login}")
    for repo in org.get_repos():
        missing = []
        contents = [f.name for f in repo.get_contents("/")]
        # Check default branch
        if repo.default_branch != "main":
            missing.append(f"default_branch ({repo.default_branch})")

        # Check topics
        try:
            topics = repo.get_topics()
            if not topics:
                missing.append("topics (none)")
        except:
            missing.append("topics (error)")

        # Check team access
        try:
            teams = list(repo.get_teams())
            if not teams:
                missing.append("teams (none)")
        except:
            missing.append("teams (error)")


        for file in required_files:
            if file not in contents:
                missing.append(file)

        if check_ci:
            try:
                ci_contents = repo.get_contents(".github/workflows/")
                if not ci_contents:
                    missing.append("CI (no workflows)")
            except:
                missing.append("CI (no workflows)")

        if missing:
            print(f"❌ {repo.name}: Missing {', '.join(missing)}")
        else:
            print(f"✅ {repo.name}: OK")
