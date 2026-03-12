mycobot ROS2 workspace
======================

This workspace contains the `mycobot_sim2real` package, which bridges trained
policies from Isaac Lab to the real myCobot 280 via ROS2.

Basic usage:

1. Build:

   ```bash
   cd ros2_ws
   colcon build --packages-select mycobot_sim2real
   source install/setup.bash
   ```

2. Run the policy node (reads `POLICY_PATH` or `policy_path` launch arg):

   ```bash
   ros2 launch mycobot_sim2real policy_node.launch.py policy_path:=/path/to/model.zip
   ```

3. Relay commands to the robot controller:

   ```bash
   ros2 launch mycobot_sim2real joint_command_publisher.launch.py
   ```

