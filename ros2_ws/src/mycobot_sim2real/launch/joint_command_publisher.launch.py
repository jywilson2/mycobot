#!/usr/bin/env python3
"""Launch joint command publisher (relay to robot controller)."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="mycobot_sim2real",
            executable="joint_command_publisher",
            name="joint_command_publisher",
            output="screen",
            parameters=[{
                "input_topic": "joint_commands",
                "output_topic": "joint_trajectory_controller/joint_trajectory",
                "joint_names": ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6"],
            }],
        ),
    ])
