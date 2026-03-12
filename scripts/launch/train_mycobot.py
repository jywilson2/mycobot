#!/usr/bin/env python3
"""
Train myCobot joint trajectory policy with Isaac Lab (RSL-RL).

Must be run with Isaac Lab's isaaclab.sh so Isaac Sim is available.
Sets PYTHONPATH to repo root and uses our env + agent configs directly.

Example (from repo root):
  isaaclab.sh -p scripts/launch/train_mycobot.py --num_envs 512 --headless
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from isaaclab.app import AppLauncher

parser = argparse.ArgumentParser(description="Train myCobot RL policy with Isaac Lab (RSL-RL).")
parser.add_argument("--num_envs", type=int, default=512)
parser.add_argument("--max_iterations", type=int, default=2000)
parser.add_argument("--seed", type=int, default=42)
parser.add_argument("--run_name", type=str, default="mycobot_ppo")
AppLauncher.add_app_launcher_args(parser)
args_cli, _ = parser.parse_known_args()

app_launcher = AppLauncher(args_cli)
simulation_app = app_launcher.app

import isaaclab_rl.rsl_rl as rsl_rl  # noqa: E402

from isaac_lab_env.agents.rsl_rl_ppo_cfg import MycobotPPORunnerCfg  # noqa: E402
from isaac_lab_env.mycobot_tasks.joint_trajectory_env_cfg import MycobotJointTrajectoryEnvCfg  # noqa: E402

def main():
    env_cfg = MycobotJointTrajectoryEnvCfg()
    env_cfg.scene.num_envs = args_cli.num_envs
    env_cfg.sim.device = args_cli.device
    env_cfg.seed = args_cli.seed

    agent_cfg = MycobotPPORunnerCfg()
    agent_cfg.max_iterations = args_cli.max_iterations
    agent_cfg.seed = args_cli.seed
    agent_cfg.run_name = args_cli.run_name

    log_dir = REPO_ROOT / "logs" / "rsl_rl" / "mycobot_joint_trajectory"
    log_dir.mkdir(parents=True, exist_ok=True)

    runner = rsl_rl.RslRlOnPolicyRunner(env_cfg, agent_cfg, log_dir=str(log_dir))
    runner.run()


if __name__ == "__main__":
    main()
    simulation_app.close()
