"""
color_detection.py

Performs real-time color detection using OpenCV.
Detects Red, Green, Blue, and Yellow objects and returns
their bounding boxes and center coordinates.
"""

import cv2
import numpy as np
import config

class ColorDetector:
    """Detects colored objects from camera frames."""
    def __init__(self):
        self.colors = {
            "Red": [
                ((0, 120, 70), (10, 255, 255)),
                ((170, 120, 70), (180, 255, 255))
            ],
            "Green": [
                ((35, 80, 80), (85, 255, 255))
            ],
            "Blue": [
                ((100, 150, 50), (140, 255, 255))
            ],
            "Yellow": [
                ((20, 100, 100), (35, 255, 255))
            ]
        }

    def detect(self, frame):
        """
    Detect colored objects in the given frame.

    Args:
        frame: Image frame captured from the camera.

    Returns:
        tuple:
            - Annotated frame
            - List of detected objects
    """
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        detected_objects = []

        for color_name, ranges in self.colors.items():

            mask = None

            for lower, upper in ranges:

                current = cv2.inRange(
                    hsv,
                    np.array(lower),
                    np.array(upper)
                )

                if mask is None:
                    mask = current
                else:
                    mask = mask + current

            kernel = np.ones((5, 5), np.uint8)

            mask = cv2.erode(mask, kernel, iterations=1)
            mask = cv2.dilate(mask, kernel, iterations=2)

            contours, _ = cv2.findContours(
                mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            for contour in contours:

                area = cv2.contourArea(contour)

                if area < config.MIN_OBJECT_AREA:
                    continue

                x, y, w, h = cv2.boundingRect(contour)

                cx = x + w // 2
                cy = y + h // 2

                detected_objects.append({
                    "color": color_name,
                    "center": (cx, cy),
                    "bbox": (x, y, w, h)
                })

                cv2.rectangle(frame,
                              (x, y),
                              (x + w, y + h),
                              (0, 255, 0),
                              2)

                cv2.circle(frame,
                           (cx, cy),
                           5,
                           (255, 0, 0),
                           -1)

                cv2.putText(
                    frame,
                    color_name,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

        return frame, detected_objects