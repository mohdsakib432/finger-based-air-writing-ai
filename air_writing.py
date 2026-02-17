import cv2
import mediapipe as mp
import numpy as np

# ================= HAND SETUP =================
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# ================= CAMERA =================
cap = cv2.VideoCapture(0)  # OBS Virtual Camera (macOS)

ret, frame = cap.read()
if not ret:
    print("❌ Failed to grab frame")
    exit()

frame = cv2.flip(frame, 1)
canvas = np.zeros_like(frame)

# ================= FINGER CONFIG =================
FINGERS = {
    "index": 8,
    "middle": 12,
    "ring": 16,
    "pinky": 20
}

COLORS = {
    "index": (0, 0, 255)  # Red
}

prev_points = {}

def fingers_up(landmarks):
    fingers = {}
    for name, tip in FINGERS.items():
        fingers[name] = (
            landmarks.landmark[tip].y <
            landmarks.landmark[tip - 2].y
        )
    return fingers

# ================= ERASER =================
def erase_at_point(canvas, point, radius=40):
    cv2.circle(canvas, point, radius, (0, 0, 0), -1)

# ================= MAIN LOOP =================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    # OBS resolution safety
    if canvas.shape != frame.shape:
        canvas = np.zeros_like(frame)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            finger_state = fingers_up(hand_landmarks)
            h, w, _ = frame.shape

            # Index finger tip
            tip = FINGERS["index"]
            x = int(hand_landmarks.landmark[tip].x * w)
            y = int(hand_landmarks.landmark[tip].y * h)

            index_up = finger_state["index"]
            middle_up = finger_state["middle"]

            if index_up and middle_up:
                # 🧽 ERASER MODE
                erase_at_point(canvas, (x, y), radius=40)
                prev_points.clear()

            elif index_up:
                # ✍️ DRAW MODE
                if "index" in prev_points:
                    cv2.line(
                        canvas,
                        prev_points["index"],
                        (x, y),
                        COLORS["index"],
                        5
                    )
                prev_points["index"] = (x, y)

            else:
                prev_points.pop("index", None)

    # Combine frame and drawing
    combined = cv2.add(frame, canvas)
    cv2.imshow("Finger Air Writing", combined)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        canvas[:] = 0  # Clear canvas

cap.release()
cv2.destroyAllWindows()
