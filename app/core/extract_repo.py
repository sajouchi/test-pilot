import docker

import json
from pathlib import Path

REPO_PATH = "/workspace/repo"

def extract_repo_context() -> dict:
    
    path = Path(REPO_PATH)
    
    needed_files = ['README.md','main.py']
    
    context = {}
    
    for files in needed_files:
        file_path = path / files
        
        if file_path.exists():
            context[files] = file_path.read_text(encoding="utf-8",
                                                 errors="replace")
    
    return json.dumps(context) 


    