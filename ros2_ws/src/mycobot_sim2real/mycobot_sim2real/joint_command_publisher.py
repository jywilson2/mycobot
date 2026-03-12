#!/usr/bin/env python3
"""
ROS2 node that subscribes to joint commands (e.g. from policy_node) and
publishes them in the format expected by the myCobot ROS2 controller.

This can be a thin relay to the topic name/type used by elephantrobotics
mycobot_ros2 (e.g. joint_trajectory_controller or custom interface).
Adjust topic names and message types in config to match your myCobot driver.
"""

from __future__ import annotations

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

# If your myCobot driver expects trajectory_msgs/JointTrajectory, use that instead
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint


class JointCommandPublisher(Node):
    """Relay joint commands to the robot controller topic."""

    def __init__(self):
        super().__init__("joint_command_publisher")
        self.declare_parameter("input_topic", "joint_commands")
        self.declare_parameter("output_topic", "joint_trajectory_controller/joint_trajectory")
        self.declare_parameter("joint_names", ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6"])
        input_topic = self.get_parameter("input_topic").get_parameter_value().string_value
        output_topic = self.get_parameter("output_topic").get_parameter_value().string_value
        self.joint_names = self.get_parameter("joint_names").get_parameter_value().string_array_value
        self._sub = self.create_subscription(
            Float64MultiArray,
            input_topic,
            self._on_command,
            10,
        )
        self._pub = self.create_publisher(
            JointTrajectory,
            output_topic,
            10,
        )

    def _on_command(self, msg: Float64MultiArray) -> None:
        traj = JointTrajectory()
        traj.joint_names = self.joint_names
        pt = JointTrajectoryPoint()
        pt.positions = list(msg.data)
        pt.velocities = [0.0] * len(msg.data)
        pt.time_from_start.sec = 0
        pt.time_from_start.nanosec = 50_000_000  # 50ms
        traj.points = [pt]
        traj.header.stamp = self.get_clock().now().to_msg()
        self._pub.publish(traj)


def main(args=None):
    rclpy.init(args=args)
    node = JointCommandPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
