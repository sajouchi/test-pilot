import tomllib
from pathlib import Path

def scan_repo(repo_path:str=None) -> list:
    """Scans the cloned repo directory to list out all relevant files

    Args:
        repo_path (str): absolute path prefered of the cloned repo directory. Defaults to None.

    Returns:
        list: paths leading to the relevant filess
    """
    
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
    """Scan for requirements and other various dependencies files

    Args:
        repo_path (str, optional): cloned repo directory path Defaults to None.
        files (list, optional): scanned files list. Defaults to None.

    Returns:
        dict: 'keys' as the specification name and 'values' as its data
    """
    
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
    """Scan for pre-existing test files in the repo scanned files

    Args:
        repo_path (str, optional): cloned repo directory path, Defaults to None.
        files (list, optional): scanned files list. Defaults to None.

    Returns:
        dict: 'keys' as the test file name and 'values' as its inside data, 
               returns 'None' if none present.
    """
    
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
    """Extracts the relevant source code, the name of the file becomes the "key" and the
        source code inside is the 'value'.

    Args:
        repo_path (str, optional): cloned repo directory path Defaults to None.
        files (list, optional): scanned files list. Defaults to None.

    Returns:
        dict: name of file as 'key', the source code inside as 'value'.
    """
    ignore = ['README.md','requirements.txt','.toml']
    
    result = {}
    
    for file in files:
        if any(i in file for i in ignore):
            continue
    
            
        with open(repo_path/file,'r',encoding="utf-8")as f:
            result[file]=f.read().replace("\n",r"\n")
    
    return result
