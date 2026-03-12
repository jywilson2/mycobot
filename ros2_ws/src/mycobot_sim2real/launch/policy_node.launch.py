#!/usr/bin/env python3
"""Launch policy node with POLICY_PATH from argument or env."""

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    policy_path_arg = DeclareLaunchArgument(
        "policy_path",
        default_value=os.environ.get("POLICY_PATH", ""),
        description="Path to trained policy (e.g. model.zip or policy.onnx)",
    )
    use_onnx_arg = DeclareLaunchArgument(
        "use_onnx",
        default_value="false",
        description="Use ONNX policy if true",
    )
    node = Node(
        package="mycobot_sim2real",
        executable="policy_node",
        name="policy_node",
        output="screen",
        parameters=[{
            "policy_path": LaunchConfiguration("policy_path"),
            "use_onnx": LaunchConfiguration("use_onnx"),
        }],
    )
    # Pass path via env so node can read it
    set_policy_env = SetEnvironmentVariable(
        name="POLICY_PATH",
        value=LaunchConfiguration("policy_path"),
    )
    return LaunchDescription([
        policy_path_arg,
        use_onnx_arg,
        set_policy_env,
        node,
    ])
