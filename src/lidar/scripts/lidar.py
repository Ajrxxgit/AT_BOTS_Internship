#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class CounterPublisher(Node):

    def __init__(self):
        super().__init__('counter_publisher')

        self.publisher_ = self.create_publisher(
            Int32,
            'scan',
            10
        )

        self.count = 0

        # Publish every second
        self.timer = self.create_timer(1.0, self.publish_count)

    def publish_count(self):
        msg = Int32()
        msg.data = self.count

        self.publisher_.publish(msg)
        self.get_logger().info(f'Published: {msg.data}')

        # Increment and wrap around after 10
        self.count = (self.count + 1) % 11


def main(args=None):
    rclpy.init(args=args)

    node = CounterPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
