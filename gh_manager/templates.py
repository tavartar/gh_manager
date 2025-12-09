"""
gh_manager.templates — Generate default files for new repos
"""

from pathlib import Path

README_TEMPLATE = "# {name}\n\nCreated with ❤️ by gh_manager."
LICENSE_TEMPLATE = """MIT License

Copyright (c) {year} {owner}

Permission is hereby granted, free of charge, to any person obtaining a copy
... (license text abbreviated for brevity)
"""
GITIGNORE_PYTHON = """
# Byte-compiled
__pycache__/
*.py[cod]

# Virtualenv
.venv/
.env/

# Logs
*.log
"""

def scaffold_repo(path: str, name: str, owner: str = "tavartar", include_license=True, include_ignore=True):
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)

    readme = p / "README.md"
    readme.write_text(README_TEMPLATE.format(name=name))

    if include_license:
        from datetime import datetime
        year = datetime.now().year
        license = p / "LICENSE"
        license.write_text(LICENSE_TEMPLATE.format(year=year, owner=owner))

    if include_ignore:
        ignore = p / ".gitignore"
        ignore.write_text(GITIGNORE_PYTHON.strip())

    print(f"✅ Scaffolding completed in {path}")
