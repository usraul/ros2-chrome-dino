import rclpy
from std_msgs.msg import String
import pygame

# Initialize Pygame and ROS
pygame.init()
rclpy.init_node('control_node', anonymous=True)

# Create a publisher for controlling the game
pub = rclpy.Publisher('game_control', String, queue_size=10)

# Control logic
def send_control_commands():
    run = True
    while run:
        userInput = pygame.key.get_pressed()
        if userInput[pygame.K_UP]:
            pub.publish("UP")
        elif userInput[pygame.K_DOWN]:
            pub.publish("DOWN")
        else:
            pub.publish("RUN")
        rclpy.sleep(0.1)

if __name__ == '__main__':
    try:
        send_control_commands()
    except rclpy.ROSInterruptException:
        pass
