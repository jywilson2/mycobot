# Training Workflow

## Prerequisites

- Isaac Sim + Isaac Lab 2.3 on DGX Spark.
- myCobot USD asset under `assets/robot/usd/` (run URDF→USD conversion first).
- GPU available (no `--headless` required for training; use it to save resources).

## Task: Isaac-Mycobot-JointTrajectory-v0

- **Observation**: 6 joint positions + 6 joint velocities (12 dims).
- **Action**: 6-D joint position targets (with PD control in sim).
- **Reward**: Alive bonus + small velocity penalty (station-keeping / smooth motion).
- **Episode length**: 10 s.

## Run training (RSL-RL PPO)

From repo root:

```bash
export ISAACLAB_PATH=~/isaaclab   # or your install path
./spark_scripts/run_training.sh --num_envs 512 --max_iterations 2000 --headless --run_name mycobot_ppo
```

Or call the training script directly:

```bash
isaaclab.sh -p scripts/launch/train_mycobot.py --num_envs 512 --max_iterations 2000 --headless
```

## Outputs

- **Directory**: `logs/rsl_rl/mycobot_joint_trajectory/<run_name>/`
- **Checkpoints**: `model_<iteration>.pt` (RSL-RL format).
- **TensorBoard**: same directory; run `tensorboard --logdir logs/rsl_rl/mycobot_joint_trajectory`.

## Using Stable-Baselines3

To train with SB3 instead of RSL-RL:

1. Register the task with `sb3_cfg_entry_point` (already in `isaac_lab_env/__init__.py`).
2. Run Isaac Lab’s SB3 train script with the task and PYTHONPATH set:

   ```bash
   export PYTHONPATH=/path/to/mycobot/repo:$PYTHONPATH
   python -c "import isaac_lab_env; isaac_lab_env.register_envs()"
   isaaclab.sh -p $ISAACLAB_PATH/scripts/reinforcement_learning/sb3/train.py --task Isaac-Mycobot-JointTrajectory-v0
   ```

3. Checkpoints will be SB3 `.zip`; use them directly in the ROS2 policy node or export to ONNX with `scripts/export/export_policy.py`.
