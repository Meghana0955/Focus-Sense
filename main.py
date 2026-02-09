import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import os
import time
import platform
import threading


# CONFIGURATION

MAX_ALLOWED_MOVES = 3
BEEP_COOLDOWN = 0.5

EYE_LEFT_THRESHOLD = 0.40
EYE_RIGHT_THRESHOLD = 0.60


# MODEL PATH

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "models",
    "face_landmarker.task"
)


# MEDIAPIPE TASKS

base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.FaceLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_faces=1
)
face_landmarker = vision.FaceLandmarker.create_from_options(options)


# LANDMARK INDICES

LEFT_EYE_CORNERS = (33, 133)
LEFT_IRIS = [468, 469, 470, 471]


# UTILITY FUNCTIONS

def iris_center(landmarks, iris_indices, w, h):
    xs, ys = [], []
    for idx in iris_indices:
        xs.append(landmarks[idx].x * w)
        ys.append(landmarks[idx].y * h)
    return int(np.mean(xs)), int(np.mean(ys))

def iris_direction(landmarks, w, h):
    left_corner = landmarks[LEFT_EYE_CORNERS[0]]
    right_corner = landmarks[LEFT_EYE_CORNERS[1]]

    left_x = left_corner.x * w
    right_x = right_corner.x * w

    iris_x, _ = iris_center(landmarks, LEFT_IRIS, w, h)
    ratio = (iris_x - left_x) / (right_x - left_x)

    if ratio < EYE_LEFT_THRESHOLD:
        return "LEFT"
    elif ratio > EYE_RIGHT_THRESHOLD:
        return "RIGHT"
    return "CENTER"


# NON-BLOCKING ALERTS

def beep_async():
    def play():
        if platform.system() == "Darwin":
            os.system("afplay /System/Library/Sounds/Ping.aiff")
        else:
            print("\a")
    threading.Thread(target=play, daemon=True).start()

def show_warning_popup():
    os.system(
        'osascript -e \'display notification "Excessive eye movement detected. Please focus on the screen." '
        'with title "Attention Warning"\''
    )


# WEBCAM SETUP

cap = cv2.VideoCapture(1, cv2.CAP_AVFOUNDATION)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("❌ Camera not accessible")
    exit()

print("✅ Press ESC or Q to exit")


# STATE VARIABLES

timestamp = 0
frame_skip = 5
frame_count = 0
last_result = None

previous_iris_state = "CENTER"
iris_move_count = 0

last_beep_time = 0
popup_shown = False

# MAIN LOOP
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(mp.ImageFormat.SRGB, rgb)

    frame_count += 1
    if frame_count % frame_skip == 0:
        result = face_landmarker.detect_for_video(mp_image, timestamp)
        last_result = result
    else:
        result = last_result

    timestamp += 1

    if result and result.face_landmarks:
        landmarks = result.face_landmarks[0]
        current_state = iris_direction(landmarks, w, h)

        # EVENT-BASED COUNTING
        if previous_iris_state == "CENTER" and current_state in ["LEFT", "RIGHT"]:
            iris_move_count += 1

            now = time.time()
            if iris_move_count > MAX_ALLOWED_MOVES:
                if not popup_shown:
                    show_warning_popup()
                    popup_shown = True

                if now - last_beep_time > BEEP_COOLDOWN:
                    beep_async()
                    last_beep_time = now

        previous_iris_state = current_state

        # VISUAL (LIGHTWEIGHT)
        iris_x, iris_y = iris_center(landmarks, LEFT_IRIS, w, h)
        cv2.circle(frame, (iris_x, iris_y), 4, (0, 0, 255), -1)

        cv2.putText(frame, f"Iris: {current_state}", (30, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.putText(frame, f"Moves: {iris_move_count}", (30, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

    cv2.imshow("Iris Attention Monitor", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

# CLEANUP
cap.release()
cv2.destroyAllWindows()
face_landmarker.close()
