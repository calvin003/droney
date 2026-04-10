from .models import DroneRobot, WorldConfig


def build_launch_py(world_file: str, urdf_file: str, robot: DroneRobot, world: WorldConfig) -> str:
    return f"""from launch import LaunchDescription
from launch.actions import ExecuteProcess


def generate_launch_description():
    gazebo = ExecuteProcess(
        cmd=['gz', 'sim', '-r', '{world_file}'],
        output='screen'
    )

    spawn = ExecuteProcess(
        cmd=['ros2', 'run', 'ros_gz_sim', 'create',
             '-name', '{robot.name}',
             '-file', '{urdf_file}',
             '-x', '0', '-y', '0', '-z', '1.5'],
        output='screen'
    )

    # Bridge common topics for testing pipelines.
    bridge = ExecuteProcess(
        cmd=['ros2', 'run', 'ros_gz_bridge', 'parameter_bridge',
             '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
             '/lidar/points@sensor_msgs/msg/PointCloud2[gz.msgs.PointCloudPacked',
             '/camera/front/image_raw@sensor_msgs/msg/Image[gz.msgs.Image',
             '/imu/data@sensor_msgs/msg/Imu[gz.msgs.IMU'],
        output='screen'
    )

    print('Launching world: {world.terrain}/{world.weather}/{world.biome}')
    return LaunchDescription([gazebo, spawn, bridge])
"""
