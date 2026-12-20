from app.core.relevant_extract import (scan_repo,scan_specifications,
                              scan_for_tests, relevant_source_code)

from pathlib import Path
import json

REPO_PATH = Path("/workspace/repo")

def main(repo_path:str=None):
    """run the analysis to extract relevant source code after
       scanning through whole cloned repo directory

    Args:
        repo_path (str, optional): cloned repo directory path Defaults to None.

    Returns:
        dict: name of file as 'key', the source code inside as 'value'.
    """
    
    files = scan_repo(repo_path=repo_path)
    specfications = scan_specifications(repo_path=repo_path,
                                        files=files)
    
    old_tests = scan_for_tests(repo_path=repo_path,
                               files=files)
    if old_tests is None:
        old_tests = {}
        
    context_source_code = relevant_source_code(repo_path=repo_path,
                                               files=files)
    
    final_context = specfications| old_tests | context_source_code
    
    return final_context

analyze_context = main(repo_path=REPO_PATH)
print(json.dumps(analyze_context))