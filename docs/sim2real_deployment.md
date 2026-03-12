# Sim-to-Real Deployment

## Overview

1. Train in Isaac Lab (sim).
2. Export or copy the policy (RSL-RL `.pt` or SB3 `.zip`, or ONNX).
3. Run the ROS2 policy node on a machine that has joint state from the real myCobot and can send commands to it.
4. Relay commands from the policy to the myCobot controller.

## Requirements

- Real myCobot 280 with existing ROS2 driver (e.g. Elephant Robotics mycobot_ros2).
- Joint state published on a topic the policy node can subscribe to (e.g. `joint_states`).
- A command topic the robot accepts (trajectory or position); the relay node can adapt message type if needed.

## Build ROS2 package

On the machine that will run the policy (Spark or a separate PC with ROS2 and the robot):

```bash
cd /path/to/mycobot/ros2_ws
colcon build --packages-select mycobot_sim2real
source install/setup.bash
```

## Run policy node

Using a Stable-Baselines3 `.zip` (trained with Isaac Lab + SB3):

```bash
source install/setup.bash
ros2 launch mycobot_sim2real policy_node.launch.py policy_path:=/path/to/model.zip
```

Using ONNX (no PyTorch on robot PC):

```bash
ros2 launch mycobot_sim2real policy_node.launch.py policy_path:=/path/to/policy.onnx use_onnx:=true
```

Ensure:

- The driver publishes `sensor_msgs/JointState` on `joint_states` with names `joint1`–`joint6`, or change the policy node’s joint list and topic to match.
- The policy was trained with the same observation order (6 pos + 6 vel).

## Run joint command relay

If the robot expects trajectory or a different topic:

```bash
ros2 launch mycobot_sim2real joint_command_publisher.launch.py
```

Configure `output_topic` in `config/policy_node.yaml` to the topic your myCobot controller subscribes to (e.g. `joint_trajectory_controller/joint_trajectory` or the driver’s custom interface).

## Topic mapping

| Our default       | Role              | Adjust to match driver        |
|-------------------|-------------------|-------------------------------|
| `joint_states`    | Input to policy   | Your driver’s state topic     |
| `joint_commands`  | Policy output     | Internal                      |
| Relay output      | To robot          | Your controller command topic |

## Safety

- Start with low gains and limited motion (e.g. small action scale or position limits).
- Use a hardware e-stop and respect workspace limits.
- Verify joint order and sign match between sim and real.
