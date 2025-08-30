#!/usr/bin/env python3

import rclpy
from std_msgs.msg import String
import pygame

# Initialize Pygame
pygame.init()

# Initialize ROS2 Node
def main(args=None):
    rclpy.init(args=args)

    # Create a Node
    node = rclpy.create_node('control_node')

    # Create a publisher for controlling the game
    pub = node.create_publisher(String, 'game_control', 10)

    # Control logic
    run = True
    while run:
        userInput = pygame.key.get_pressed()

        # Send control commands based on key presses
        if userInput[pygame.K_UP]:
            pub.publish(String(data="UP"))
        elif userInput[pygame.K_DOWN]:
            pub.publish(String(data="DOWN"))
        else:
            pub.publish(String(data="RUN"))

        # Sleep to throttle loop
        rclpy.spin_once(node, timeout_sec=0.1)

    # Shutdown ROS2
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
