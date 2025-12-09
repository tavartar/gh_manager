"""
gh_manager.bulk_issues — Create multiple issues from CSV or Markdown
"""

import csv
from .session import SessionContext

def import_issues_from_csv(repo_name, csv_path):
    ctx = SessionContext()
    repo = ctx.get_org().get_repo(repo_name)

    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            title = row.get("title")
            body = row.get("body", "")
            labels = [l.strip() for l in row.get("labels", "").split(",") if l.strip()]
            assignees = [a.strip() for a in row.get("assignees", "").split(",") if a.strip()]

            issue = repo.create_issue(
                title=title,
                body=body,
                labels=labels,
                assignees=assignees
            )
            print(f"✅ Created issue #{issue.number}: {title}")
