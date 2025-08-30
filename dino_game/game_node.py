#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import pygame
import os
import random

# Initialize Pygame
pygame.init()

# Global Constants
SCREEN_HEIGHT = 600
SCREEN_WIDTH = 1100
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Load images
RUNNING = [pygame.image.load(os.path.join("Assets/Dino", "DinoRun1.png")),
           pygame.image.load(os.path.join("Assets/Dino", "DinoRun2.png"))]
JUMPING = pygame.image.load(os.path.join("Assets/Dino", "DinoJump.png"))
DUCKING = [pygame.image.load(os.path.join("Assets/Dino", "DinoDuck1.png")),
           pygame.image.load(os.path.join("Assets/Dino", "DinoDuck2.png"))]

# Dinosaur class
class Dinosaur:
    X_POS = 80
    Y_POS = 310
    Y_POS_DUCK = 340
    JUMP_VEL = 8.5

    def __init__(self):
        self.duck_img = DUCKING
        self.run_img = RUNNING
        self.jump_img = JUMPING

        self.dino_duck = False
        self.dino_run = True
        self.dino_jump = False

        self.step_index = 0
        self.jump_vel = self.JUMP_VEL
        self.image = self.run_img[0]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.X_POS
        self.dino_rect.y = self.Y_POS

    def update(self, control):
        if control == "UP" and not self.dino_jump:
            self.dino_duck = False
            self.dino_run = False
            self.dino_jump = True
        elif control == "DOWN" and not self.dino_jump:
            self.dino_duck = True
            self.dino_run = False
            self.dino_jump = False
        elif control == "RUN":
            self.dino_duck = False
            self.dino_run = True
            self.dino_jump = False

    def duck(self):
        self.image = self.duck_img[self.step_index // 5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.X_POS
        self.dino_rect.y = self.Y_POS_DUCK
        self.step_index += 1

    def run(self):
        self.image = self.run_img[self.step_index // 5]
        self.dino_rect = self.image.get_rect()
        self.dino_rect.x = self.X_POS
        self.dino_rect.y = self.Y_POS
        self.step_index += 1

    def jump(self):
        self.image = self.jump_img
        if self.dino_jump:
            self.dino_rect.y -= self.jump_vel * 4
            self.jump_vel -= 0.8
        if self.jump_vel < - self.JUMP_VEL:
            self.dino_jump = False
            self.jump_vel = self.JUMP_VEL

    def draw(self, SCREEN):
        SCREEN.blit(self.image, (self.dino_rect.x, self.dino_rect.y))

# ROS2 Node to handle game control
class GameControlNode(Node):
    def __init__(self):
        super().__init__('game_control_node')
        self.publisher_ = self.create_publisher(String, 'game_control', 10)
        self.subscription = self.create_subscription(String, 'game_control', self.control_callback, 10)
        self.subscription  # Prevent unused variable warning

    def control_callback(self, msg):
        control = msg.data
        self.get_logger().info(f"Received control command: {control}")
        self.send_control_commands(control)

    def send_control_commands(self, control):
        userInput = pygame.key.get_pressed()
        if control == "UP":
            userInput[pygame.K_UP] = True
        elif control == "DOWN":
            userInput[pygame.K_DOWN] = True
        else:
            userInput[pygame.K_UP] = False
            userInput[pygame.K_DOWN] = False

# Game loop logic
def game_logic():
    player = Dinosaur()
    run = True
    clock = pygame.time.Clock()
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        SCREEN.fill((255, 255, 255))

        # You can use control here from ROS2 message or direct keyboard events
        control = pygame.key.get_pressed()

        player.update(control)
        player.draw(SCREEN)

        pygame.display.update()
        clock.tick(30)

def main(args=None):
    rclpy.init(args=args)

    # Create ROS2 Node for controlling the game
    game_control_node = GameControlNode()

    try:
        game_logic()  # Start the game loop
        rclpy.spin(game_control_node)  # Keep the node active
    except KeyboardInterrupt:
        pass
    finally:
        game_control_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
