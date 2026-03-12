#!/usr/bin/env bash
# Launch Isaac Sim with myCobot scene (GUI). Use from Spark or with nvidia-sync.
# Set ISAACLAB_PATH to your Isaac Lab install if isaaclab.sh is not on PATH.

set -e
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT"

if [[ -n "${ISAACLAB_PATH}" ]]; then
  SCRIPT="${ISAACLAB_PATH}/isaaclab.sh"
  [[ -f "$SCRIPT" ]] || { echo "isaaclab.sh not found: $SCRIPT"; exit 1; }
  exec "$SCRIPT" -p scripts/launch/run_mycobot_env.py "$@"
else
  exec isaaclab.sh -p scripts/launch/run_mycobot_env.py "$@"
fi
