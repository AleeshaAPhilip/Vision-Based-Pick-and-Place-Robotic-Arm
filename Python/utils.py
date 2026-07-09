import cv2


def draw_text(frame, text, position):
    cv2.putText(
        frame,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )


def draw_center(frame, center):
    cv2.circle(
        frame,
        center,
        5,
        (255, 0, 0),
        -1
    )