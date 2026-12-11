
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():

    nav2_params = os.path.join(
        get_package_share_directory('shim_navigation'),
        'config',
        'nav2_params.yaml'
    )

    nav2_launch = os.path.join(
        get_package_share_directory('turtlebot3_navigation2'),
        'launch',
        'navigation2.launch.py'
    )

    map_dir = os.path.join(
        get_package_share_directory('turtlebot3_navigation2'),
        'map',
        'map.yaml'
    )

    use_sim_time = LaunchConfiguration('use_sim_time')
    params_file = LaunchConfiguration('params_file')
    map_file = LaunchConfiguration('map')

    return LaunchDescription([

        DeclareLaunchArgument(
            'use_sim_time',
            default_value='True'
        ),

        DeclareLaunchArgument(
            'params_file',
            default_value=nav2_params
        ),

        DeclareLaunchArgument(
            'map',
            default_value=map_dir
        ),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(nav2_launch),
            launch_arguments={
                'use_sim_time': use_sim_time,
                'params_file': params_file,
                'map': map_file,
            }.items(),
        ),
    ])
