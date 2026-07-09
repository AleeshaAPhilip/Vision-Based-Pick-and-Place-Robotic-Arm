"""
serial_controller.py

Handles serial communication between Python
and the Arduino Uno.
"""

import serial
import time


class SerialController:
    """Manages communication with the Arduino."""
    def __init__(self, port="COM3", baudrate=9600):
        self.serial_port = None

        try:
            self.serial_port = serial.Serial(
                port=port,
                baudrate=baudrate,
                timeout=1
            )

            time.sleep(2)

            print(f"[INFO] Connected to {port}")

        except Exception as e:
            print(f"[ERROR] Unable to connect: {e}")

    def send_command(self, command):
        if self.serial_port and self.serial_port.is_open:

            self.serial_port.write(command.encode())

            print(f"[TX] {command}")

    def close(self):
        if self.serial_port:
            self.serial_port.close()
            print("[INFO] Serial connection closed")