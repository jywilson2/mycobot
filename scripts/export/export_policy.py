#!/usr/bin/env python3
"""
Export a trained policy for deployment (e.g. ONNX for ROS2 policy_node).

Supports:
- Stable-Baselines3 PPO .zip -> ONNX (optional, for CPU inference without torch).
- Copy/symlink the .zip for deployment (policy_node can load SB3 directly).

Usage:
  python scripts/export/export_policy.py --checkpoint logs/rsl_rl/mycobot_joint_trajectory/run_xxx/model.pt
  python scripts/export/export_policy.py --checkpoint logs/sb3/model.zip --format onnx
"""

from __future__ import annotations

import argparse
from pathlib import Path


def _get_parser():
    p = argparse.ArgumentParser(description="Export trained policy for deployment.")
    p.add_argument("--checkpoint", type=Path, required=True, help="Path to checkpoint (e.g. model.pt or model.zip)")
    p.add_argument("--output", type=Path, default=None, help="Output path (default: same dir as checkpoint)")
    p.add_argument("--format", choices=["onnx", "copy"], default="copy", help="Export format")
    return p


def export_onnx(checkpoint: Path, output: Path) -> None:
    """Export SB3 or RSL-RL policy to ONNX."""
    try:
        import torch
    except ImportError:
        raise RuntimeError("PyTorch required for ONNX export. pip install torch")
    if checkpoint.suffix == ".zip":
        try:
            from stable_baselines3 import PPO
        except ImportError:
            raise RuntimeError("stable_baselines3 required for .zip. pip install stable-baselines3")
        model = PPO.load(str(checkpoint))
        policy = model.policy
    else:
        # Assume RSL-RL .pt checkpoint
        state = torch.load(checkpoint, map_location="cpu")
        # RSL-RL saves actor_critic state_dict; we need the model structure
        raise NotImplementedError("RSL-RL .pt export: use Isaac Lab's export script or convert to SB3 first")
    output.parent.mkdir(parents=True, exist_ok=True)
    dummy_obs = torch.randn(1, 12)  # 6 pos + 6 vel
    torch.onnx.export(
        policy,
        dummy_obs,
        str(output),
        input_names=["obs"],
        output_names=["action"],
        dynamic_axes={"obs": {0: "batch"}, "action": {0: "batch"}},
    )
    print("Exported ONNX:", output)


def main():
    args = _get_parser().parse_args()
    ckpt = args.checkpoint.resolve()
    if not ckpt.exists():
        raise FileNotFoundError(ckpt)
    out = args.output or (ckpt.parent / (ckpt.stem + "_export"))
    if args.format == "onnx":
        out = out.with_suffix(".onnx") if out.suffix != ".onnx" else out
        export_onnx(ckpt, out)
    else:
        out = out.with_suffix(ckpt.suffix)
        import shutil
        shutil.copy2(ckpt, out)
        print("Copied checkpoint to:", out)


if __name__ == "__main__":
    main()
