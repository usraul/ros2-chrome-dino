# ROS2 Robot Game Control

## Overview
This project implements a game control system using ROS2 and Pygame. The system consists of two nodes:
- `control_node.py`: Captures keyboard inputs and publishes control commands.
- `game_node.py`: Subscribes to control commands and updates the game accordingly.

## Prerequisites
Ensure that you have the following installed:
- ROS2 Humble
- Python 3
- Pygame

## Installation
1. Install ROS2 Humble following the official guide: [ROS2 Installation](https://docs.ros.org/en/humble/Installation.html)
2. Install required Python packages:
   ```bash
   pip install pygame
   ```
3. Clone or copy the project files into a ROS2 workspace.

## Usage
1. Source your ROS2 environment:
   ```bash
   source /opt/ros/humble/setup.bash
   ```
2. Navigate to the workspace and build it:
   ```bash
   colcon build
   source install/setup.bash
   ```
3. Run the `game_node.py` to start the game:
   ```bash
   ros2 run <package_name> game_node.py
   ```
4. In a separate terminal, run the `control_node.py` to enable keyboard input:
   ```bash
   ros2 run <package_name> control_node.py
   ```

## Important Notes
- The game assets (images) are locally stored with specific names. You need to update the paths in `game_node.py` to correctly reference the images used in your system.
- Ensure that both nodes are running in separate terminals for proper communication.

## Troubleshooting
- If ROS2 commands are not recognized, check that you have sourced the environment setup script.
- If the game does not respond to keyboard inputs, ensure that `control_node.py` is running and publishing messages.
- Verify that the correct topic names are used for communication between nodes.

## License
This project is distributed under the MIT License. Modify and use it as needed.

