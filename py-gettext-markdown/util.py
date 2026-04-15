import os
import subprocess
def verify_path(root):
    if not os.path.exists(root):
        verify_path(os.path.join(root, "../"))
        os.mkdir(root)
        print(f"dir {root} has been created")

def exec_cmd(cmd):
    print(cmd)
    subprocess.run(cmd, shell=True)
