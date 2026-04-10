from .models import DroneRobot


def build_robot_urdf(robot: DroneRobot) -> str:
    sensor_plugins: list[str] = []
    for sensor in robot.sensors:
        if sensor.sensor_type in {"camera", "depth_camera"}:
            sensor_plugins.append(
                f"""
    <gazebo reference='{sensor.frame}'>
      <sensor name='{sensor.name}' type='camera'>
        <update_rate>{sensor.hz}</update_rate>
        <topic>{sensor.topic}</topic>
      </sensor>
    </gazebo>"""
            )
        elif sensor.sensor_type == "lidar":
            sensor_plugins.append(
                f"""
    <gazebo reference='{sensor.frame}'>
      <sensor name='{sensor.name}' type='gpu_lidar'>
        <update_rate>{sensor.hz}</update_rate>
        <topic>{sensor.topic}</topic>
        <ray><range><max>{sensor.range_m or 100}</max></range></ray>
      </sensor>
    </gazebo>"""
            )
        else:
            sensor_plugins.append(
                f"""
    <gazebo reference='{sensor.frame}'>
      <plugin name='{sensor.name}_plugin' filename='libgazebo_ros_{sensor.sensor_type}.so'>
        <topicName>{sensor.topic}</topicName>
      </plugin>
    </gazebo>"""
            )

    return f"""<?xml version='1.0'?>
<robot name='{robot.name}'>
  <link name='base_link'>
    <inertial>
      <mass value='{robot.mass_kg}'/>
      <origin xyz='0 0 0'/>
    </inertial>
    <visual><geometry><box size='0.2 0.2 0.08'/></geometry></visual>
    <collision><geometry><box size='0.2 0.2 0.08'/></geometry></collision>
  </link>
  {''.join(f"<link name='{sensor.frame}'/>" for sensor in robot.sensors)}
  {''.join(sensor_plugins)}
</robot>
"""
