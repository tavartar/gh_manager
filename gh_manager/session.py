"""
gh_manager.session — GitHub session context abstraction
"""

from github import Github
from .auth import get_github_token
import os

class SessionContext:
    def __init__(self):
        self.token = get_github_token()
        self.org_name = os.getenv("GITHUB_ORG", "")
        self.client = Github(self.token)

    def get_authenticated_user(self):
        return self.client.get_user()

    def get_org(self):
        if not self.org_name:
            raise ValueError("GITHUB_ORG is not set in environment.")
        return self.client.get_organization(self.org_name)
