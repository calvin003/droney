from pathlib import Path

from droney_sim.pipeline import build_simulation_bundle
from droney_sim.prompt_parser import parse_world_prompt


def test_prompt_parser_maps_keywords() -> None:
    cfg = parse_world_prompt("snowing urban tundra")
    assert cfg.weather == "snowing"
    assert cfg.terrain == "urban"
    assert cfg.biome == "tundra"


def test_pipeline_generates_files(tmp_path: Path) -> None:
    bundle = build_simulation_bundle("sandy rural", output_dir=str(tmp_path))
    assert Path(bundle["world"]).exists()
    assert Path(bundle["robot"]).exists()
    assert Path(bundle["launch"]).exists()

    world_text = Path(bundle["world"]).read_text(encoding="utf-8")
    assert "<dust>" in world_text

    robot_text = Path(bundle["robot"]).read_text(encoding="utf-8")
    assert "gpu_lidar" in robot_text
