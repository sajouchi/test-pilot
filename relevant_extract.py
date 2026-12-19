import re
import tomllib

from pathlib import Path

def scan_repo(repo_path:str=None) -> list:
    
    ignore = ['.git','.gitignore',".venv", "__pycache__","__init__.py"] # files to ignore
    
    path = Path(repo_path)
    result = []

    for file in path.rglob("*"): # go through each file and inside sub directory too
        if not file.is_file():
            continue
        
        if any(part in ignore for part in file.parts):
            continue # ignore unwanted files through occurence those type file
        
        result.append(file.relative_to(path).as_posix()) # in relative path format

    return result

def detect_language():
    pass

def detect_frameworks():
    pass

def scan_specifications(repo_path:str=None,
                        files:list=None) -> dict:
    
    for file in files:
        if "pyproject.toml" in file:
            dependency_file = file
            break
    
    result = {}
    
    with open(repo_path/dependency_file, "rb")as file:
        f = tomllib.load(file)
        result['dependencies'] = f['project']['dependencies']
        result['requires_python'] = f['project']['requires-python']
    
    return result 

def scan_for_tests(repo_path:str=None,
                   files:list=None):
    
    result = {}
    
    for file in files:
        if file == "pytest.ini":
            with open(repo_path/file,'r',encoding="utf-8") as f:
                result['pytest.ini'] = f.read().replace("\n",r"\n")

        if file.startswith("tests/"):
            with open(repo_path/file,'r',encoding="utf-8") as f:
                result[file] = (f.read()).replace("\n",r"\n")
    
    if result:
        return result
    else:
        return None

def relevant_source_code(repo_path:str=None,
                         files:list=None)->dict:
    
    ignore = ['README.md','requirements.txt','.toml']
    
    result = {}
    
    for file in files:
        if any(i in file for i in ignore):
            continue
    
            
        with open(repo_path/file,'r',encoding="utf-8")as f:
            result[file]=f.read().replace("\n",r"\n")
    
    return result

