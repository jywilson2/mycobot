#!/usr/bin/env bash
# Launch Isaac Sim with full GUI on the DGX Spark (GPU). Use when connected via nvidia-sync
# so the desktop acts as remote display; simulation and rendering run on the Spark GPU.

set -e
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export DISPLAY="${DISPLAY:-:0}"

# Set to your Isaac Lab install root (e.g. ~/isaaclab) if not already in environment
if [[ -z "${ISAACLAB_PATH}" ]]; then
  if [[ -d "${HOME}/isaaclab" ]]; then
    export ISAACLAB_PATH="${HOME}/isaaclab"
  else
    echo "Set ISAACLAB_PATH to your Isaac Lab install directory."
    exit 1
  fi
fi

ISAACLAB_SH="${ISAACLAB_PATH}/isaaclab.sh"
[[ -f "$ISAACLAB_SH" ]] || { echo "Not found: $ISAACLAB_SH"; exit 1; }

# Do not pass --headless; GUI is required. Run with no script to open Isaac Sim app, or pass -p script.py
exec "$ISAACLAB_SH" "$@"
