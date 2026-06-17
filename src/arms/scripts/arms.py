#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String

class ArmControlNode(Node):
    def __init__(self):
        super().__init__('arm_control_node')
        
        # 1. Subscriber to watch the robot's movement
        self.subscription = self.create_subscription(
            Twist,
            'cmd_vel',
            self.cmd_vel_callback,
            10)
            
        # 2. Publisher to send commands to the arms
        self.arm_publisher = self.create_publisher(String, 'arm_command', 10)
        
        self.get_logger().info('Arm Control Node started. Listening to /cmd_vel...')

    def cmd_vel_callback(self, msg):
        arm_msg = String()

        # LOGIC:
        # If linear.x is 0, it means the robot is STOPPED.
        # Requirement: When robot doesn't move, arms should move.
        if msg.linear.x == 0.0:
            arm_msg.data = "ARMS_MOVING"
            self.get_logger().info("Robot is STOPPED -> Moving Arms!")
        else:
            arm_msg.data = "ARMS_STOPPED"
            self.get_logger().info("Robot is MOVING -> Stopping Arms.")

        # Publish the arm status
        self.arm_publisher.publish(arm_msg)

def main(args=None):
    rclpy.init(args=args)
    node = ArmControlNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
