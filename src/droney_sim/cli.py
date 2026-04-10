from __future__ import annotations

import argparse

from .pipeline import build_simulation_bundle


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate prompt-driven drone world + ROS2 simulation bundle")
    parser.add_argument("--prompt", required=True, help="e.g. 'snowing urban tundra world with dense buildings'")
    parser.add_argument("--output-dir", default="generated")
    args = parser.parse_args()

    paths = build_simulation_bundle(prompt=args.prompt, output_dir=args.output_dir)
    print("Generated simulation bundle:")
    for key, value in paths.items():
        print(f"- {key}: {value}")


if __name__ == "__main__":
    main()
