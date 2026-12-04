"""Launch file that starts all robot nodes together."""

from launch import LaunchDescription
from launch import LaunchService
from launch_ros.actions import Node


def generate_launch_description():
    """Generate the launch description for the full robot stack."""
    joy_node = Node(
        package='joy',
        executable='joy_node',
        name='joy',
        output='screen',
    )

    joystick_motor = Node(
        package='robot',
        executable='joystick_mirror',
        name='joystick_motor',
        output='screen',
    )

    pwm_node = Node(
        package='robot',
        executable='pwm_conversion',
        name='pwm_node',
        output='screen',
        parameters=[{
            'L': 1000,
            'H': 2000,
            'neutral_pwm': 1500,
            'publish_rate_hz': 20.0,
            'command_timeout_sec': 0.5,
        }],
    )

    serial_send_node = Node(
        package='robot',
        executable='serial_send_node',
        name='serial_send_node',
        output='screen',
    )

    return LaunchDescription([
        joy_node,
        joystick_motor,
        pwm_node,
        serial_send_node,
    ])


if __name__ == '__main__':
    LaunchService().execute(generate_launch_description())
