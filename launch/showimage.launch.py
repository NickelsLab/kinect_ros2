import launch_ros

import launch


def generate_launch_description():
    start_driver = launch.substitutions.LaunchConfiguration("start_driver")

    return launch.LaunchDescription(
        [
            launch.actions.DeclareLaunchArgument(
                "start_driver",
                default_value="false",
                description="Whether to also start kinect_ros2_node driver",
            ),
            launch_ros.actions.Node(
                package="kinect_ros2",
                executable="kinect_ros2_node",
                name="kinect_ros2",
                namespace="kinect",
                condition=launch.conditions.IfCondition(start_driver),
            ),
            launch_ros.actions.Node(
                package="image_tools",
                executable="showimage",
                name="rgb_showimage",
                parameters=[{"window_name": "RGB"}],
                remappings=[("image", "kinect/image_raw")],
            ),
            launch_ros.actions.Node(
                package="image_tools",
                executable="showimage",
                name="depth_showimage",
                parameters=[{"window_name": "Depth"}],
                remappings=[("image", "kinect/depth/image_raw")],
            ),
        ]
    )
