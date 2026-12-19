import subprocess

DEPTH = 1
CLONE_COMMAND = "git clone "

REPO_URL = "https://github.com/katzuuu-nyan/test-repo"

REPO_FOLDER = "clone_repo" 

run = subprocess.run(["git","clone",REPO_URL,REPO_FOLDER],
                    text=False)

if run:
    print("Done...")