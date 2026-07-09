import cv2

from color_detection import ColorDetector
from serial_controller import SerialController


def main():

    detector = ColorDetector()

    # Change COM3 if your Arduino uses another COM port
    arduino = SerialController(port="COM3", baudrate=9600)

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Unable to open camera.")
        return

    last_command = None

    print("Press 'Q' to quit.")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame, objects = detector.detect(frame)

        if len(objects) > 0:

            color = objects[0]["color"]

            command_map = {
                "Red": "R",
                "Green": "G",
                "Blue": "B",
                "Yellow": "Y"
            }

            command = command_map[color]

            if command != last_command:
                arduino.send_command(command)
                last_command = command

        cv2.imshow("Vision Based Pick-and-Place Robotic Arm", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

    cap.release()
    arduino.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()