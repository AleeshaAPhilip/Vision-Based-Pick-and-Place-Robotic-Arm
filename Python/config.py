"""
config.py

Stores all configurable project settings,
including camera, serial communication,
and object detection parameters.
"""

# Camera Configuration
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Serial Communication
SERIAL_PORT = "COM3"
BAUD_RATE = 9600

# Minimum contour area for object detection
MIN_OBJECT_AREA = 700

# Display Settings
WINDOW_NAME = "Vision-Based Pick-and-Place Robotic Arm"

# Servo Commands
COMMANDS = {
    "Red": "R",
    "Green": "G",
    "Blue": "B",
    "Yellow": "Y"
}