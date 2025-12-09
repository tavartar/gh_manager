"""
gh_manager.config — Configuration loader
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Add shared config access here
def get_config_var(key: str, default=None):
    return os.getenv(key, default)
