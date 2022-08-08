#!/bin/bash
# This script can be run to check if the folder running the script is a git repo
if git rev-parse --git-dir > /dev/null 2>&1; then
  : # This is a valid git repository (but the current working
    # directory may not be the top level.
    # Check the output of the git rev-parse command if you care)
    echo "is git repo"
else
  : # this is not a git repository
  echo "not git repo"
fi
