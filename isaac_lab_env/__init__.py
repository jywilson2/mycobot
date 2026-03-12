# myCobot Isaac Lab environments - register with gymnasium for Isaac Lab 2.3
from __future__ import annotations

import gymnasium as gym

from . import agents

__all__ = ["register_envs"]


def register_envs() -> None:
    """Register myCobot tasks with gymnasium."""
    gym.register(
        id="Isaac-Mycobot-JointTrajectory-v0",
        entry_point="isaaclab.envs:ManagerBasedRLEnv",
        disable_env_checker=True,
        kwargs={
            "env_cfg_entry_point": "isaac_lab_env.mycobot_tasks.joint_trajectory_env_cfg:MycobotJointTrajectoryEnvCfg",
            "rsl_rl_cfg_entry_point": f"{agents.__name__}.rsl_rl_ppo_cfg:MycobotPPORunnerCfg",
            "sb3_cfg_entry_point": f"{agents.__name__}:sb3_ppo_cfg.yaml",
        },
    )
