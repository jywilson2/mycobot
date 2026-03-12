# Robot assets (myCobot 280)

## Layout

- **urdf/** – Robot description. `mycobot_280.urdf` is a simplified placeholder; for best sim-to-real match, replace with the official URDF and meshes from [Elephant Robotics mycobot_ros](https://github.com/elephantrobotics/mycobot_ros) (e.g. `mycobot_description/urdf/`).
- **meshes/** – Optional. If your URDF references mesh files, put them here (or adjust paths in the URDF). The placeholder URDF uses primitive shapes only.
- **usd/** – Output of `scripts/convert/urdf_to_usd.py`. The Isaac Lab env expects `mycobot_280.usd` or `mycobot_280/mycobot_280.usd` here; adjust `isaac_lab_env/mycobot_tasks/joint_trajectory_env_cfg.py` if the converter writes a different path.

## One-time setup

1. (Optional) Copy official myCobot 280 URDF and meshes into `urdf/` and `meshes/`.
2. From repo root, run URDF → USD conversion inside Isaac Lab:
   ```bash
   ./scripts/convert/urdf_to_usd.sh
   ```
3. Confirm `assets/robot/usd/` contains the robot USD before training.
