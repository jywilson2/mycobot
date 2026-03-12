# Copyright (c) 2025 myCobot sim-to-real project.
# Isaac Lab 2.3 compatible joint trajectory tracking task for myCobot 280.

from __future__ import annotations

from pathlib import Path

import isaaclab.sim as sim_utils
from isaaclab.assets import ArticulationCfg, AssetBaseCfg
from isaaclab.envs import ManagerBasedRLEnvCfg
from isaaclab.managers import EventTermCfg as EventTerm
from isaaclab.managers import ObservationGroupCfg as ObsGroup
from isaaclab.managers import ObservationTermCfg as ObsTerm
from isaaclab.managers import RewardTermCfg as RewTerm
from isaaclab.managers import SceneEntityCfg
from isaaclab.managers import TerminationTermCfg as DoneTerm
from isaaclab.scene import InteractiveSceneCfg
from isaaclab.utils import configclass

# Default path to repo assets (set MYCOBOT_REPO_PATH or run from repo root)
_REPO_ROOT = Path(__file__).resolve().parents[3]
_ASSETS_USD = _REPO_ROOT / "assets" / "robot" / "usd"
_MYCOBOT_USD = _ASSETS_USD / "mycobot_280.usd"
if not _MYCOBOT_USD.exists():
    _MYCOBOT_USD = _ASSETS_USD / "mycobot_280" / "mycobot_280.usd"

MYCOBOT_JOINT_NAMES = ["joint1", "joint2", "joint3", "joint4", "joint5", "joint6"]


def _mycobot_articulation_cfg(usd_path: Path | None = None) -> ArticulationCfg:
    path = usd_path or _MYCOBOT_USD
    return ArticulationCfg(
        prim_path="{ENV_REGEX_NS}/Robot",
        spawn=sim_utils.UsdFileCfg(usd_path=str(path)),
        init_state=ArticulationCfg.InitialStateCfg(
            pos=(0.0, 0.0, 0.0),
            joint_pos={j: 0.0 for j in MYCOBOT_JOINT_NAMES},
        ),
        actuators={
            "shoulder": sim_utils.ImplicitActuatorCfg(
                joint_names_expr=MYCOBOT_JOINT_NAMES,
                effort_limit_sim=10.0,
                velocity_limit_sim=1.0,
                stiffness=80.0,
                damping=4.0,
            ),
        },
    )


@configclass
class MycobotJointTrajectorySceneCfg(InteractiveSceneCfg):
    """Scene with ground, lights, and myCobot 280."""

    ground = AssetBaseCfg(
        prim_path="/World/ground",
        spawn=sim_utils.GroundPlaneCfg(size=(10.0, 10.0)),
    )

    robot: ArticulationCfg = _mycobot_articulation_cfg()

    dome_light = AssetBaseCfg(
        prim_path="/World/DomeLight",
        spawn=sim_utils.DomeLightCfg(color=(0.9, 0.9, 0.9), intensity=500.0),
    )


# Import MDP terms from Isaac Lab (joint_pos_rel, joint_vel_rel, joint_pos_target_l2, etc.)
from isaaclab.envs import mdp as base_mdp  # noqa: E402


@configclass
class ActionsCfg:
    """Joint position actions for 6 DOF arm."""

    joint_pos = base_mdp.JointPositionActionCfg(
        asset_name="robot",
        joint_names=MYCOBOT_JOINT_NAMES,
        scale=0.5,
        use_default_offset=True,
    )


@configclass
class ObservationsCfg:
    """Observations: joint positions and velocities (target can be added via commands)."""

    @configclass
    class PolicyCfg(ObsGroup):
        joint_pos = ObsTerm(func=base_mdp.joint_pos_rel)
        joint_vel = ObsTerm(func=base_mdp.joint_vel_rel)

        def __post_init__(self) -> None:
            self.enable_corruption = False
            self.concatenate_terms = True

    policy: PolicyCfg = PolicyCfg()


@configclass
class EventCfg:
    """Reset: randomize joint positions slightly for diversity."""

    reset_joints = EventTerm(
        func=base_mdp.reset_joints_by_offset,
        mode="reset",
        params={
            "asset_cfg": SceneEntityCfg("robot", joint_names=MYCOBOT_JOINT_NAMES),
            "position_range": (-0.1, 0.1),
            "velocity_range": (-0.1, 0.1),
        },
    )


@configclass
class RewardsCfg:
    """Reward: encourage low velocity (station-keeping / smooth motion)."""

    alive = RewTerm(func=base_mdp.is_alive, weight=0.1)
    joint_vel_penalty = RewTerm(
        func=base_mdp.joint_vel_l1,
        weight=-0.01,
        params={"asset_cfg": SceneEntityCfg("robot", joint_names=MYCOBOT_JOINT_NAMES)},
    )


@configclass
class TerminationsCfg:
    time_out = DoneTerm(func=base_mdp.time_out, time_out=True)


@configclass
class MycobotJointTrajectoryEnvCfg(ManagerBasedRLEnvCfg):
    """Configuration for myCobot 280 joint trajectory (station-keeping) RL task."""

    scene: MycobotJointTrajectorySceneCfg = MycobotJointTrajectorySceneCfg(
        num_envs=512,
        env_spacing=2.0,
        clone_in_fabric=True,
    )
    observations: ObservationsCfg = ObservationsCfg()
    actions: ActionsCfg = ActionsCfg()
    events: EventCfg = EventCfg()
    rewards: RewardsCfg = RewardsCfg()
    terminations: TerminationsCfg = TerminationsCfg()

    def __post_init__(self) -> None:
        self.decimation = 2
        self.episode_length_s = 10.0
        self.viewer.eye = (2.0, 2.0, 1.5)
        self.sim.dt = 1.0 / 120.0
        self.sim.render_interval = self.decimation
