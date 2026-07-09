"""
main.py

Main application for the Vision-Based Pick-and-Place Robotic Arm.
Captures video, detects object colors, and sends commands
to the Arduino for robotic arm control.
"""

import cv2
from logger import Logger
from color_detection import ColorDetector
from serial_controller import SerialController
import config


def main():

    detector = ColorDetector()

    arduino = SerialController(
        port=config.SERIAL_PORT,
        baudrate=config.BAUD_RATE
    )

    cap = cv2.VideoCapture(config.CAMERA_INDEX)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    if not cap.isOpened():
        Logger.error("Unable to open camera.")
        return

    last_command = None

    Logger.info("Starting Vision-Based Pick-and-Place Robotic Arm")
    Logger.info("Press 'Q' to quit.")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame, objects = detector.detect(frame)

        if objects:

            color = objects[0]["color"]

            command = config.COMMANDS[color]

            if command != last_command:

                arduino.send_command(command)

                last_command = command

        cv2.imshow(config.WINDOW_NAME, frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    arduino.close()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()