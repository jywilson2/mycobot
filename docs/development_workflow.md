# Development Workflow

## Environment

- **Machine**: Nvidia DGX Spark (Ubuntu 24.04), GPU for Isaac Sim and training.
- **IDE**: Cursor over nvidia-sync; code lives on Spark, desktop is remote display.
- **Python**: 3.10+; Isaac Sim / Isaac Lab provide their own Python when using `isaaclab.sh`.

## 1. Clone and layout

```bash
cd /path/on/spark
# clone or copy repo
cd mycobot
```

## 2. Isaac Lab and Isaac Sim

- Install Isaac Sim and Isaac Lab 2.3 per [Isaac Lab docs](https://isaac-sim.github.io/IsaacLab/).
- Set `ISAACLAB_PATH` to the Isaac Lab root (e.g. `~/isaaclab`) so `isaaclab.sh` is used by the scripts.

## 3. Convert URDF to USD

From repo root, with Isaac Lab environment active:

```bash
./scripts/convert/urdf_to_usd.sh
# or
$ISAACLAB_PATH/isaaclab.sh -p scripts/convert/urdf_to_usd.py --output assets/robot/usd
```

Output: `assets/robot/usd/` (or a subfolder with the robot USD). The Isaac Lab env config points to `assets/robot/usd/mycobot_280.usd` or `assets/robot/usd/mycobot_280/mycobot_280.usd`; adjust `joint_trajectory_env_cfg.py` if your path differs.

## 4. Run simulation (GUI)

On the Spark (with nvidia-sync so you see the window):

```bash
./spark_scripts/launch_isaac_sim_gui.sh
# Then in Isaac Sim: open scene or run our env script.
# Or run the env directly:
./spark_scripts/visualize_policy.sh
```

Or run the env script that spawns the myCobot scene:

```bash
isaaclab.sh -p scripts/launch/run_mycobot_env.py --num_envs 16
```

## 5. Train

Headless (recommended for long runs):

```bash
./spark_scripts/run_training.sh --num_envs 512 --max_iterations 2000 --headless
```

With GUI:

```bash
./spark_scripts/run_training.sh --num_envs 128
```

Logs and checkpoints: `logs/rsl_rl/mycobot_joint_trajectory/<run_name>/`.

## 6. Export policy

For ROS2 deployment (e.g. SB3 `.zip`):

```bash
# Copy checkpoint to a known path
cp logs/rsl_rl/mycobot_joint_trajectory/run_xxx/model_1000.pt ./deployed_model.pt
# Or export to ONNX (if supported by your training backend)
python scripts/export/export_policy.py --checkpoint logs/sb3/model.zip --format onnx --output policy.onnx
```

## 7. ROS2 (on Spark or another machine with ROS2 + myCobot driver)

```bash
cd ros2_ws
colcon build --packages-select mycobot_sim2real
source install/setup.bash
export POLICY_PATH=/path/to/model.zip
ros2 launch mycobot_sim2real policy_node.launch.py policy_path:=$POLICY_PATH
# In another terminal: joint command relay to robot
ros2 launch mycobot_sim2real joint_command_publisher.launch.py
```

Adjust `joint_states` and command topic names in the nodes to match your myCobot ROS2 driver.
