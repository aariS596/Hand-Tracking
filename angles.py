import os
import math
import urllib.request

import cv2 as cv
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions
from mediapipe.tasks.python.vision import (
    HandLandmarker,
    HandLandmarkerOptions,
    HandLandmarksConnections,
    RunningMode,
)

MODEL_URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
MODEL_PATH = os.path.join(os.path.dirname(__file__), "hand_landmarker.task")

finger_joints = {
    "Thumb": (4, 3, 2),
    "Index": (8, 6, 5),
    "Middle": (12, 10, 9),
    "Ring": (16, 14, 13),
    "Pinky": (20, 18, 17),
}


def ensure_model():
    if os.path.exists(MODEL_PATH):
        return MODEL_PATH

    print(f"Downloading hand model to {MODEL_PATH}...")
    urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
    return MODEL_PATH


def calculate_angle(a, b, c):
    BA = (a.x - b.x, a.y - b.y)
    BC = (c.x - b.x, c.y - b.y)
    dot_product = BA[0] * BC[0] + BA[1] * BC[1]
    magnitude_BA = math.sqrt(BA[0] ** 2 + BA[1] ** 2)
    magnitude_BC = math.sqrt(BC[0] ** 2 + BC[1] ** 2)
    if magnitude_BA == 0 or magnitude_BC == 0:
        return 0
    angle = math.acos(max(-1, min(1, dot_product / (magnitude_BA * magnitude_BC))))
    return math.degrees(angle)


def draw_hand_landmarks(image, landmarks):
    height, width = image.shape[:2]

    for connection in HandLandmarksConnections.HAND_CONNECTIONS:
        start = landmarks[connection.start]
        end = landmarks[connection.end]
        start_point = (int(start.x * width), int(start.y * height))
        end_point = (int(end.x * width), int(end.y * height))
        cv.line(image, start_point, end_point, (0, 255, 0), 2)

    for point in landmarks:
        x = int(point.x * width)
        y = int(point.y * height)
        cv.circle(image, (x, y), 4, (0, 0, 255), -1)


model_path = ensure_model()
base_options = BaseOptions(model_asset_path=model_path)
options = HandLandmarkerOptions(
    base_options=base_options,
    running_mode=RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5,
)
landmarker = HandLandmarker.create_from_options(options)

cap = cv.VideoCapture(0, cv.CAP_DSHOW)
if not cap.isOpened():
    raise RuntimeError("Could not open webcam.")

cv.namedWindow("Hand Tracking", cv.WINDOW_NORMAL)
timestamp_ms = 0

while cap.isOpened():
    success, image = cap.read()
    if not success:
        raise RuntimeError("Could not read webcam.")

    image = cv.flip(image, 1)
    image_rgb = cv.cvtColor(image, cv.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
    timestamp_ms += 33
    result = landmarker.detect_for_video(mp_image, timestamp_ms)

    if result.hand_landmarks:
        hand_landmarks = result.hand_landmarks[0]
        draw_hand_landmarks(image, hand_landmarks)

        y = 40
        for finger_name, (a, b, c) in finger_joints.items():
            angle = calculate_angle(hand_landmarks[a], hand_landmarks[b], hand_landmarks[c])
            cv.putText(
                image,
                f"{finger_name}: {int(angle)}",
                (20, y),
                cv.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2,
            )
            y += 30

    cv.imshow("Hand Tracking", image)
    if cv.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv.destroyAllWindows()