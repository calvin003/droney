from dataclasses import dataclass, field


@dataclass(slots=True)
class WorldConfig:
    terrain: str = "rural"
    weather: str = "clear"
    biome: str = "temperate"
    size_m: int = 500
    seed: int = 42


@dataclass(slots=True)
class SensorSpec:
    name: str
    sensor_type: str
    topic: str
    frame: str
    hz: int
    horizontal_fov_deg: float | None = None
    range_m: float | None = None


@dataclass(slots=True)
class DroneRobot:
    name: str = "droney_x1"
    geometry: str = "quad_x"
    arm_length_m: float = 0.35
    mass_kg: float = 1.8
    sensors: list[SensorSpec] = field(default_factory=list)

    @staticmethod
    def with_default_sensors(name: str = "droney_x1") -> "DroneRobot":
        return DroneRobot(
            name=name,
            sensors=[
                SensorSpec(
                    name="front_rgb",
                    sensor_type="camera",
                    topic="/camera/front/image_raw",
                    frame="camera_front_link",
                    hz=30,
                    horizontal_fov_deg=90,
                ),
                SensorSpec(
                    name="down_depth",
                    sensor_type="depth_camera",
                    topic="/camera/down/depth",
                    frame="camera_down_link",
                    hz=20,
                    horizontal_fov_deg=87,
                ),
                SensorSpec(
                    name="lidar_360",
                    sensor_type="lidar",
                    topic="/lidar/points",
                    frame="lidar_link",
                    hz=15,
                    range_m=120,
                ),
                SensorSpec(
                    name="imu",
                    sensor_type="imu",
                    topic="/imu/data",
                    frame="imu_link",
                    hz=200,
                ),
                SensorSpec(
                    name="gps",
                    sensor_type="gps",
                    topic="/gps/fix",
                    frame="gps_link",
                    hz=10,
                ),
            ],
        )
