#!/usr/bin/env python3
"""
ROS2 node that loads a trained policy (e.g. SB3 .zip or ONNX) and publishes
observation and action topics. Runs on the same machine as the robot driver;
observations come from joint state, actions are published as joint commands.

Compatible with myCobot ROS2 drivers: subscribes to joint_states, publishes
to a joint command topic that the myCobot controller accepts.
"""

from __future__ import annotations

import os
from pathlib import Path

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray

# Policy loading: support Stable-Baselines3 .zip (torch) or ONNX
try:
    import numpy as np
except ImportError:
    np = None


class PolicyNode(Node):
    """Loads a trained policy and runs inference on joint_states -> joint commands."""

    def __init__(self, policy_path: str | None = None, command_topic: str = "joint_commands", use_onnx: bool = False):
        super().__init__("policy_node")
        self.declare_parameter("policy_path", os.environ.get("POLICY_PATH", ""))
        self.declare_parameter("use_onnx", use_onnx)
        path = policy_path or self.get_parameter("policy_path").get_parameter_value().string_value
        self.policy_path = Path(path).expanduser().resolve() if path else None
        if self.policy_path and not self.policy_path.exists():
            raise FileNotFoundError(f"Policy not found: {self.policy_path}")

        raw = self.get_parameter("use_onnx").value
        if isinstance(raw, bool):
            self.use_onnx = raw
        else:
            self.use_onnx = str(raw).lower() in ("1", "true", "yes")
        self.policy = None
        self.obs = None
        self.joint_names = [
            "joint1", "joint2", "joint3", "joint4", "joint5", "joint6"
        ]

        self._sub = self.create_subscription(
            JointState,
            "joint_states",
            self._on_joint_states,
            10,
        )
        self._pub = self.create_publisher(
            Float64MultiArray,
            command_topic,
            10,
        )
        if self.policy_path:
            self._load_policy()

    def _load_policy(self) -> None:
        if self.use_onnx or str(self.policy_path).endswith(".onnx"):
            self._load_onnx()
        else:
            self._load_sb3()

    def _load_onnx(self) -> None:
        try:
            import onnxruntime as ort
        except ImportError:
            self.get_logger().error("onnxruntime not installed. pip install onnxruntime")
            return
        path = str(self.policy_path) if self.policy_path.suffix == ".onnx" else str(self.policy_path / "policy.onnx")
        self.policy = ort.InferenceSession(path, providers=["CPUExecutionProvider"])
        self.get_logger().info("Loaded ONNX policy: %s" % path)

    def _load_sb3(self) -> None:
        try:
            from stable_baselines3 import PPO
        except ImportError:
            self.get_logger().error("stable_baselines3 not installed. pip install stable-baselines3")
            return
        self.policy = PPO.load(str(self.policy_path))
        self.get_logger().info("Loaded SB3 policy: %s" % self.policy_path)

    def _on_joint_states(self, msg: JointState) -> None:
        if self.policy is None:
            return
        # Build obs: [joint_pos[6], joint_vel[6]] to match training
        name_to_pos = dict(zip(msg.name, msg.position))
        name_to_vel = dict(zip(msg.name, msg.velocity))
        pos = [name_to_pos.get(j, 0.0) for j in self.joint_names]
        vel = [name_to_vel.get(j, 0.0) for j in self.joint_names]
        obs = np.array([pos + vel], dtype=np.float32)
        action = self._predict(obs)
        cmd = Float64MultiArray()
        cmd.data = action.flatten().tolist()
        self._pub.publish(cmd)

    def _predict(self, obs: "np.ndarray"):
        if hasattr(self.policy, "predict"):
            action, _ = self.policy.predict(obs, deterministic=True)
            return action
        # ONNX
        input_name = self.policy.get_inputs()[0].name
        out = self.policy.run(None, {input_name: obs})
        return out[0]


def main(args=None):
    rclpy.init(args=args)
    node = PolicyNode()
    if not node.policy_path:
        node.get_logger().error("Set policy_path launch arg or POLICY_PATH env to the trained model")
        raise SystemExit(1)
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
