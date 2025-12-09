"""
gh_manager.main — Entry point to run FastAPI server
"""

import uvicorn
from gh_manager.api import app

if __name__ == "__main__":
    uvicorn.run("gh_manager.api:app", host="0.0.0.0", port=8000, reload=True)
