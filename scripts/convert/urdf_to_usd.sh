#!/usr/bin/env bash
# Run URDF→USD conversion inside Isaac Lab environment.
# Set ISAACLAB_PATH to your Isaac Lab install (e.g. ~/isaaclab) if not in PATH.

set -e
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT"

if [[ -n "${ISAACLAB_PATH}" ]]; then
  SCRIPT="${ISAACLAB_PATH}/isaaclab.sh"
  if [[ ! -f "$SCRIPT" ]]; then
    echo "ISAACLAB_PATH set but isaaclab.sh not found: $SCRIPT"
    exit 1
  fi
  exec "$SCRIPT" -p scripts/convert/urdf_to_usd.py "$@"
else
  # Assume isaaclab.sh is on PATH (e.g. after sourcing Isaac Lab env)
  exec isaaclab.sh -p scripts/convert/urdf_to_usd.py "$@"
fi
