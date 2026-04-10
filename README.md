# droney-sim

Prompt-driven drone simulation world generator with ROS2/Gazebo-ready exports.

You can now generate worlds like:
- sandy rural desert
- snowing urban tundra
- foggy coastal

Then automatically:
1. Build a simulation world (`world.sdf`)
2. Build a drone robot (`robot.urdf`) with common sensors
3. Build a ROS2 launch file (`sim.launch.py`) with topic bridges

## Features

- **Promptable world synthesis** (terrain/weather/biome)
- **Robot geometry + sensor plug-ins** (camera, depth camera, lidar, imu, gps)
- **ROS2-style simulation output** (Gazebo world + URDF + launch)
- **One-command pipeline** for generating complete simulation bundles

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
droney-sim --prompt "snowing urban tundra with dense obstacles" --output-dir generated/snow_urban
```

Output:
- `generated/.../world.sdf`
- `generated/.../robot.urdf`
- `generated/.../sim.launch.py`

## Example prompts

- `"sandy rural desert with long visibility"`
- `"snowing urban tundra with tall buildings"`
- `"foggy coastal temperate morning"`

## What this gives you (today)

- A high-quality **software skeleton** for world generation and robot/sensor integration
- Files you can iterate in Gazebo + ROS2 pipelines
- A clear extension point for adding richer procedural assets, map APIs, and learned generators

## Next upgrades (recommended)

- Asset packs per terrain type (roads, vegetation, props, buildings)
- Sensor noise/weather degradation models
- Domain randomization profiles for training robustness
- Mission/task templates (inspection, SAR, delivery)
