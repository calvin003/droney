from pathlib import Path

from .models import DroneRobot
from .prompt_parser import parse_world_prompt
from .robot_builder import build_robot_urdf
from .ros2_export import build_launch_py
from .world_generator import build_world_sdf


def build_simulation_bundle(prompt: str, output_dir: str = "generated") -> dict[str, str]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    world_cfg = parse_world_prompt(prompt)
    robot = DroneRobot.with_default_sensors()

    world_sdf = build_world_sdf(world_cfg)
    urdf = build_robot_urdf(robot)

    world_file = out / "world.sdf"
    robot_file = out / "robot.urdf"
    launch_file = out / "sim.launch.py"

    world_file.write_text(world_sdf, encoding="utf-8")
    robot_file.write_text(urdf, encoding="utf-8")
    launch_file.write_text(build_launch_py(str(world_file), str(robot_file), robot, world_cfg), encoding="utf-8")

    return {
        "world": str(world_file),
        "robot": str(robot_file),
        "launch": str(launch_file),
    }
