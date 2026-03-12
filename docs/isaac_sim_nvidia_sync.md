# Running Isaac Sim Through nvidia-sync

## Setup

- **DGX Spark**: runs Isaac Sim and training; has the GPU.
- **Desktop**: runs Cursor IDE and displays the GUI via nvidia-sync (remote display).

## nvidia-sync

nvidia-sync (or your chosen remote desktop / X forwarding) streams the Spark’s desktop to your local machine. The Spark is the compute node; your desktop is the viewer.

1. Connect to the Spark (SSH, nvidia-sync client, or similar).
2. On the Spark, set `DISPLAY` so the GUI has a target (e.g. the nvidia-sync virtual display).
3. Launch Isaac Sim or Isaac Lab scripts on the Spark; the window appears in your remote session.

## Launching Isaac Sim with GUI

From the Spark (in the synced session):

```bash
cd /path/to/mycobot
./spark_scripts/launch_isaac_sim_gui.sh
```

This runs Isaac Sim **with** GUI (no `--headless`). Rendering and simulation run on the Spark’s GPU; frames are sent to your desktop over nvidia-sync.

## Headless training

When you don’t need to see the sim:

```bash
./spark_scripts/run_training.sh --headless
```

No display is needed; training runs entirely on the Spark.

## If the window doesn’t appear

- Confirm `DISPLAY` on the Spark (e.g. `echo $DISPLAY`).
- Ensure the nvidia-sync (or X11) server is running and that the Spark is configured to use it.
- Try launching a simple GUI app on the Spark (e.g. `xclock`) to verify display forwarding.
- For headless, ensure no code requests a display (our training script uses `--headless` to avoid that).
