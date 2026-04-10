from .models import WorldConfig


def build_world_sdf(config: WorldConfig) -> str:
    base_texture = {
        "desert": "sand",
        "tundra": "snow",
        "forest": "grass_forest",
        "temperate": "grass",
    }.get(config.biome, "grass")

    weather_effect = {
        "snowing": "<snow><rate>0.6</rate></snow>",
        "rainy": "<rain><rate>0.7</rate></rain>",
        "foggy": "<fog><density>0.03</density></fog>",
        "windy": "<wind><linear_velocity>9</linear_velocity></wind>",
        "sandy": "<dust><density>0.07</density></dust>",
        "clear": "",
    }[config.weather]

    clutter = {
        "urban": "<include><uri>model://city_block</uri></include>",
        "rural": "<include><uri>model://farm_house</uri></include>",
        "industrial": "<include><uri>model://warehouse</uri></include>",
        "coastal": "<include><uri>model://pier</uri></include>",
        "mountain": "<include><uri>model://rocky_hills</uri></include>",
    }[config.terrain]

    return f"""<sdf version='1.9'>
  <world name='gen_world'>
    <physics type='ode'>
      <max_step_size>0.002</max_step_size>
      <real_time_update_rate>500</real_time_update_rate>
    </physics>
    <scene>
      <ambient>0.4 0.4 0.4 1</ambient>
      <background>0.7 0.8 0.9 1</background>
      {weather_effect}
    </scene>
    <model name='terrain_plane'>
      <static>true</static>
      <link name='ground'>
        <collision name='collision'>
          <geometry><plane><normal>0 0 1</normal><size>{config.size_m} {config.size_m}</size></plane></geometry>
        </collision>
        <visual name='visual'>
          <geometry><plane><normal>0 0 1</normal><size>{config.size_m} {config.size_m}</size></plane></geometry>
          <material><script><name>{base_texture}</name></script></material>
        </visual>
      </link>
    </model>
    {clutter}
  </world>
</sdf>
"""
