#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
from geometry_msgs.msg import Twist


class LidarControlNode(Node):

    def __init__(self):
        super().__init__('lidar_subscriber_node')

        self.subscription = self.create_subscription(
            Int32,
            'scan',
            self.lidar_callback,
            10
        )

        self.publisher_ = self.create_publisher(
            Twist,
            'cmd_vel',
            10
        )

        self.get_logger().info(
            'Lidar Subscriber Node started. Waiting for scan data...'
        )

    def lidar_callback(self, msg):

        distance = msg.data

        cmd = Twist()

        if distance <= 3:
            cmd.linear.x = 0.0
            self.get_logger().info(
                f'Distance: {distance} -> COMMAND: STOP'
            )
        else:
            cmd.linear.x = 0.5
            self.get_logger().info(
                f'Distance: {distance} -> COMMAND: MOVE'
            )

        self.publisher_.publish(cmd)


def main(args=None):
    rclpy.init(args=args)

    node = LidarControlNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
