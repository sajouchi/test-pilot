import docker
import subprocess

import uuid

DEPTH = "1"
REPO_PATH = "/workspace/repo"

def create_volume()->str:
    """generate a docker volume with random name

    Returns:
        str: docker volume generated name
    """
    
    vl_name = str(uuid.uuid4())[:12]
    
    run = subprocess.run(['docker','volume','create',vl_name],
                         text=False)
    
    return vl_name        
        
def clone_repo(url:str,vl_name:str=None):
    """clone the github repository through the given url of repository

    Args:
        url (str): github repo url
        vl_name (str, optional): persistent docker volume to store the repo files. Defaults to None.

    Returns:
        str : success repo clone message
    """
    
    client = docker.from_env()
    
    try:
        client.containers.run(image = "alpine/git",
                              command=f"clone --depth {DEPTH} {url} {REPO_PATH} ",
                              volumes={f"{vl_name}":{"bind":f"{REPO_PATH}","mode":"rw"}},
                              remove=True)

        return 'cloned repo successfully...'
        
    except Exception as e:
        print(e)
        raise

def run_repo_code(vl_name:str=None):

    client = docker.from_env()
    
    try:
        output = client.containers.run(image="python:3.13-alpine",
                                       command=f"python {REPO_PATH}/main.py",
                                       volumes={f'{vl_name}':{"bind":f"{REPO_PATH}","mode":"ro"}},
                                       remove=True)
        
        return output
    
    except Exception as e:
        print(e)
        raise
    
### TEST RUNS ###

vl_create = create_volume()
print("volume name -> ", vl_create)

test1 = clone_repo(url="https://github.com/katzuuu-nyan/test-repo",vl_name=vl_create)
print(test1)

test1_output = run_repo_code(vl_name=vl_create)
print(test1_output.decode("utf-8").strip())