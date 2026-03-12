# myCobot 280 Sim-to-Real with Isaac Sim & Isaac Lab

Sim-to-real workflow for the Elephant Robotics myCobot 280 (6 DOF) using **Nvidia Isaac Sim**, **Isaac Lab** (RL), and **ROS2** on an Nvidia DGX Spark workstation.

## Overview

- **Simulation**: Isaac Sim with myCobot USD assets; Isaac Lab 2.3 for reinforcement learning.
- **Training**: Joint trajectory control task; training runs on the Spark (GUI or headless).
- **Deployment**: ROS2 nodes load the trained policy and publish joint commands to the real robot.

## Repository Structure

```
mycobot/
├── assets/                 # Simulation assets
│   ├── robot/              # myCobot URDF, meshes, converted USD
│   └── scenes/             # Isaac Sim scene files
├── isaac_lab_env/          # Isaac Lab RL environment (v2.3)
│   ├── mycobot_tasks/      # Joint trajectory task, env configs
│   └── agents/             # RL agent configs (e.g. RSL-RL, SB3)
├── ros2_ws/                # ROS2 workspace
│   └── src/mycobot_sim2real/  # Policy node, joint command publisher
├── scripts/                # Tools and launchers
│   ├── convert/            # URDF → USD conversion
│   ├── export/             # Policy export (e.g. ONNX)
│   └── launch/             # Training and simulation launchers
├── spark_scripts/          # DGX Spark–specific scripts
└── docs/                   # Additional documentation
```

## Development Workflow

1. **Environment**: Ubuntu 24.04 on DGX Spark; Isaac Sim with GPU; Cursor via nvidia-sync (remote display).
2. **Assets**: Convert myCobot URDF to USD with `scripts/convert/urdf_to_usd.py` (run inside Isaac Sim/Isaac Lab context).
3. **Simulation**: Launch Isaac Sim with GUI using `spark_scripts/launch_isaac_sim_gui.sh`; open scene from `assets/scenes/`.
4. **Training**: Run Isaac Lab training with `scripts/launch/train_mycobot.sh` (see Training Workflow below).
5. **Export**: Export policy for deployment with `scripts/export/export_policy.py`.

## Training Workflow

1. Activate Isaac Lab environment (see [Isaac Lab docs](https://isaac-sim.github.io/IsaacLab/)).
2. Run training (example with RSL-RL):
   ```bash
   ./spark_scripts/run_training.sh --num_envs 512 --headless
   ```
3. Checkpoints go to `logs/rsl_rl/` (or as configured).
4. Visualize with `spark_scripts/visualize_policy.sh` (with GUI).

## Sim-to-Real Deployment

1. Build ROS2 workspace: `cd ros2_ws && colcon build --packages-select mycobot_sim2real`.
2. Source: `source install/setup.bash`.
3. Launch policy node (loads trained policy): `ros2 launch mycobot_sim2real policy_node.launch.py policy_path:=/path/to/model.zip`.
4. Ensure myCobot ROS2 driver is running; the policy node publishes joint commands to the robot.

## Running Isaac Sim Through nvidia-sync

- **nvidia-sync**: Syncs your Cursor IDE and desktop to the Spark; the Spark runs Isaac Sim with GPU; your desktop shows the GUI.
- Start Isaac Sim on the Spark with `spark_scripts/launch_isaac_sim_gui.sh` so it uses the local GPU and displays via your remote session.
- For headless training, use `--headless` in the training script; no display is required.

## Requirements

- Nvidia DGX Spark, Ubuntu 24.04
- Isaac Sim (compatible with Isaac Lab 2.3)
- Isaac Lab 2.3
- ROS2 (Humble or later)
- Python 3.10+
- myCobot 280 + existing myCobot ROS2 drivers

## Quick Start

```bash
# 1. Convert URDF to USD (from Isaac Lab Python environment)
./scripts/convert/urdf_to_usd.sh

# 2. Train (headless example)
./spark_scripts/run_training.sh --num_envs 512 --headless

# 3. Deploy to robot
source ros2_ws/install/setup.bash
ros2 launch mycobot_sim2real policy_node.launch.py policy_path:=/path/to/model.zip
```

See [docs/README.md](docs/README.md) for the full documentation index and detailed workflows.
