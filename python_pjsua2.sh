#!/bin/bash
# Wrapper script to run Python with pjsua2 library path set
# Usage: ./python_pjsua2.sh your_script.py

export LD_LIBRARY_PATH=/mnt/c/Users/chand/Downloads/chandra88/pjproject-install/lib:/mnt/c/Users/chand/Downloads/chandra88/pjproject/pjsip/lib:$LD_LIBRARY_PATH

python3.12 "$@"
