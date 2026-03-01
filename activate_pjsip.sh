#!/bin/bash
# Activate pjsip virtual environment with library paths

# Set library path for pjsua2 shared libraries
export LD_LIBRARY_PATH=/mnt/c/Users/chand/Downloads/chandra88/pjproject-install/lib:/mnt/c/Users/chand/Downloads/chandra88/pjproject/pjsip/lib:$LD_LIBRARY_PATH

# Activate the virtual environment
source /mnt/c/Users/chand/Downloads/chandra88/pjsip-venv/bin/activate

echo "pjsip-venv activated with LD_LIBRARY_PATH set"
echo "You can now use pjsua2 in Python"
