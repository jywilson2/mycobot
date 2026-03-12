#!/usr/bin/env bash
# Run Isaac Lab environment with a trained policy for visualization (GUI on Spark).
# Pass checkpoint path via POLICY_CHECKPOINT or --checkpoint (if we add play script).

set -e
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"
export PYTHONPATH="${REPO_ROOT}:${PYTHONPATH:-}"

if [[ -z "${ISAACLAB_PATH}" ]]; then
  [[ -d "${HOME}/isaaclab" ]] && export ISAACLAB_PATH="${HOME}/isaaclab" || true
fi

# Run the sim env with GUI (no training); for policy playback we'd load checkpoint and step.
if [[ -n "${ISAACLAB_PATH}" ]] && [[ -f "${ISAACLAB_PATH}/isaaclab.sh" ]]; then
  exec "${ISAACLAB_PATH}/isaaclab.sh" -p scripts/launch/run_mycobot_env.py "$@"
else
  exec isaaclab.sh -p scripts/launch/run_mycobot_env.py "$@"
fi
