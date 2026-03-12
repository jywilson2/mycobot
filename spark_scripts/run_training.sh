#!/usr/bin/env bash
# Run Isaac Lab training for myCobot on the Spark. Supports headless (no GUI) or with viewer.
# Ensure ISAACLAB_PATH is set and repo is on PYTHONPATH (or use -p from repo root).

set -e
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

export PYTHONPATH="${REPO_ROOT}:${PYTHONPATH:-}"

if [[ -z "${ISAACLAB_PATH}" ]]; then
  [[ -d "${HOME}/isaaclab" ]] && export ISAACLAB_PATH="${HOME}/isaaclab" || true
fi

if [[ -n "${ISAACLAB_PATH}" ]] && [[ -f "${ISAACLAB_PATH}/isaaclab.sh" ]]; then
  exec "${ISAACLAB_PATH}/isaaclab.sh" -p scripts/launch/train_mycobot.py "$@"
else
  exec isaaclab.sh -p scripts/launch/train_mycobot.py "$@"
fi
