#!/usr/bin/env python3
"""
Convert myCobot 280 URDF to USD for Isaac Sim / Isaac Lab.

Must be run within Isaac Sim or Isaac Lab Python environment so that
isaaclab.sim.converters.urdf_converter is available.

Usage (from repo root, with isaaclab.sh or Isaac Sim Python):
  python scripts/convert/urdf_to_usd.py
  python scripts/convert/urdf_to_usd.py --urdf assets/robot/urdf/mycobot_280.urdf --output assets/robot/usd
"""

from __future__ import annotations

import argparse
from pathlib import Path


def _get_parser():
    parser = argparse.ArgumentParser(
        description="Convert myCobot URDF to USD for Isaac Sim."
    )
    parser.add_argument(
        "--urdf",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "assets" / "robot" / "urdf" / "mycobot_280.urdf",
        help="Path to URDF file",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "assets" / "robot" / "usd",
        help="Output directory for USD file(s)",
    )
    parser.add_argument(
        "--fix-base",
        action="store_true",
        default=True,
        help="Fix robot base to world (default: True)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force reconversion even if USD exists",
    )
    return parser


def main() -> None:
    args = _get_parser().parse_args()
    urdf_path = args.urdf.resolve()
    output_dir = args.output.resolve()

    if not urdf_path.exists():
        raise FileNotFoundError(f"URDF not found: {urdf_path}")

    output_dir.mkdir(parents=True, exist_ok=True)

    # Lazy import so this script can be run only inside Isaac Sim / Isaac Lab
    from isaaclab.sim.converters.urdf import UrdfConverter, UrdfConverterCfg

    cfg = UrdfConverterCfg(
        asset_path=str(urdf_path),
        force_usd_conversion=args.force,
        fix_base=args.fix_base,
        make_instanceable=True,
        collision_approximation="convexDecomposition",
        density=0.0,  # use URDF masses
        default_drive_type="none",
        default_drive_stiffness=0.0,
        default_drive_damping=0.0,
    )
    converter = UrdfConverter(cfg)
    usd_path = converter.convert(str(output_dir))
    print(f"Converted URDF to USD: {usd_path}")


if __name__ == "__main__":
    main()
