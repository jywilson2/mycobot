#!/usr/bin/env python3
"""Run myCobot Isaac Lab env with GUI (no training). For visualization and debugging."""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from isaaclab.app import AppLauncher
parser = __import__("argparse").ArgumentParser()
AppLauncher.add_app_launcher_args(parser)
args = parser.parse_args()
app_launcher = AppLauncher(args)
simulation_app = app_launcher.app

import gymnasium as gym
import torch
import isaac_lab_env
from isaac_lab_env.mycobot_tasks.joint_trajectory_env_cfg import MycobotJointTrajectoryEnvCfg

isaac_lab_env.register_envs()
env_cfg = MycobotJointTrajectoryEnvCfg()
env_cfg.scene.num_envs = getattr(args, "num_envs", 16)
env_cfg.sim.device = getattr(args, "device", "cuda:0")
env = gym.make("Isaac-Mycobot-JointTrajectory-v0", cfg=env_cfg)
env.reset()
while simulation_app.is_running():
    with torch.inference_mode():
        obs, _, _, _, _ = env.step(env.action_manager.action * 0.0)  # zero action
env.close()
simulation_app.close()
