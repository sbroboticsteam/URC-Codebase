"""Launch description for the joy node."""

from launch import LaunchDescription
from launch import LaunchService
from launch_ros.actions import Node


def generate_launch_description():
    """Generate the launch description for the joy node."""
    joy_node = Node(
        package='joy',
        executable='joy_node',
        name='joy',
        output='screen',
    )

    return LaunchDescription([
        joy_node,
    ])


if __name__ == '__main__':
    LaunchService().execute(generate_launch_description())
