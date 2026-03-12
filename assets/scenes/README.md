# Isaac Sim scenes

Place Isaac Sim scene USD files here.

## Creating the myCobot scene

1. Launch Isaac Sim with GUI (`spark_scripts/launch_isaac_sim_gui.sh`).
2. Convert URDF to USD first: run `scripts/convert/urdf_to_usd.py` from the Isaac Lab Python environment.
3. In Isaac Sim: **File → Open** and open `../robot/usd/mycobot_280.usd` (or the path where the converter wrote the USD).
4. Add a ground plane / stage lighting if desired, then **File → Save As** to save to this folder (e.g. `mycobot_280_scene.usd`).

Alternatively, the Isaac Lab environment loads the robot USD programmatically; a pre-built scene file is optional for standalone visualization.
