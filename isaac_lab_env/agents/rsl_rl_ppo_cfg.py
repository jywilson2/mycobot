# RSL-RL PPO agent config for myCobot joint trajectory task (Isaac Lab 2.3).

from __future__ import annotations

from isaaclab.utils import configclass
from isaaclab_rl.rsl_rl import RslRlOnPolicyRunnerCfg, RslRlPpoAlgorithmCfg, RslRlPpoPolicyCfg


@configclass
class MycobotPPORunnerCfg(RslRlOnPolicyRunnerCfg):
    """PPO runner config for myCobot 280 6-DOF joint task."""

    num_steps_per_env = 24
    max_iterations = 2000
    save_interval = 50
    experiment_name = "mycobot_joint_trajectory"
    empirical_normalization = False
    policy: RslRlPpoPolicyCfg = RslRlPpoPolicyCfg(
        actor_hidden_dims=[128, 128],
        critic_hidden_dims=[128, 128],
        activation="elu",
    )
    algorithm: RslRlPpoAlgorithmCfg = RslRlPpoAlgorithmCfg(
        learning_rate=3.0e-4,
        num_learning_epochs=5,
        num_mini_batches=4,
        clip_param=0.2,
        gamma=0.99,
        lam=0.95,
        value_loss_coef=1.0,
        entropy_coef=0.005,
        max_grad_norm=1.0,
    )
