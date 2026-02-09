# trackers/eye_tracker.py
import numpy as np

LEFT_EYE_CORNERS = (33, 133)
LEFT_IRIS = [468, 469, 470, 471]

def iris_center(landmarks, iris_indices, w, h):
    xs, ys = [], []
    for idx in iris_indices:
        xs.append(landmarks[idx].x * w)
        ys.append(landmarks[idx].y * h)
    return int(np.mean(xs)), int(np.mean(ys))

def eyeball_direction(landmarks, w, h, left_thresh, right_thresh):
    left_corner = landmarks[LEFT_EYE_CORNERS[0]]
    right_corner = landmarks[LEFT_EYE_CORNERS[1]]

    left_x = left_corner.x * w
    right_x = right_corner.x * w

    iris_x, _ = iris_center(landmarks, LEFT_IRIS, w, h)
    ratio = (iris_x - left_x) / (right_x - left_x)

    if ratio < left_thresh:
        return "LEFT"
    elif ratio > right_thresh:
        return "RIGHT"
    return "CENTER"
