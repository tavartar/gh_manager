"""
gh_manager.auth — GitHub token loader
"""

import os
from dotenv import load_dotenv

load_dotenv()

def get_github_token():
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("❌ GITHUB_TOKEN not found in environment or .env file.")
    return token
