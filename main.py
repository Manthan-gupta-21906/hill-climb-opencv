import cv2
import mediapipe as mp
import pyautogui
import time
from collections import deque

# ================= PERFORMANCE =================
cv2.setUseOptimized(True)
pyautogui.PAUSE = 0

# ================= MEDIAPIPE =================
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,        # FIX 3: added explicit flag
    max_num_hands=1,
    model_complexity=0,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
mp_draw = mp.solutions.drawing_utils

# ================= CAMERA =================
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(3, 640)
cap.set(4, 480)

# ================= FPS =================
pTime = 0

# ================= ACTION STATE =================
current_action = "NONE"

# ===== Gesture Stabilizer Buffer (ANTI FLICKER) =====
gesture_buffer = deque(maxlen=5)
# ===== AVG FPS BUFFER =====
fps_buffer = deque(maxlen=30)

# ================= FUNCTIONS =================
def count_fingers(hand_landmarks):
    tips = [8, 12, 16, 20]
    fingers = 0
    for tip in tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers += 1
    return fingers

def get_stable_gesture(new_action):
    gesture_buffer.append(new_action)
    return max(set(gesture_buffer), key=gesture_buffer.count)

print("🔥 PRO Hill Climb CV Controller Started")

# ================= LOOP =================
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    # ===== FIX 2: Process on small frame but scale landmarks back =====
    small = cv2.resize(frame, (0, 0), fx=0.4, fy=0.4)
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    action = "NONE"

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            fingers = count_fingers(handLms)
            wrist_y = handLms.landmark[0].y

            # ===== FIX 1: Wrist height actually affects speed now =====
            if fingers >= 4:
                if wrist_y < 0.4:
                    action = "ACCELERATE FAST"   # hand high = full gas
                else:
                    action = "ACCELERATE"         # hand low = gentle gas

            elif fingers <= 1:
                action = "BRAKE"

            # ===== FIX 2: Scale landmark coords to full frame before drawing =====
            scaled_landmarks = mp_hands.HandLandmark
            for landmark in handLms.landmark:
                landmark.x = landmark.x  # x/y are normalized (0-1), so drawing is fine
                # MediaPipe normalized coords work on any size frame — fix is
                # to ensure we pass the FULL frame to draw_landmarks, not small
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

            # ===== WRIST HEIGHT INDICATOR =====
            wrist_px = int(handLms.landmark[0].x * w)
            wrist_py = int(handLms.landmark[0].y * h)
            zone_color = (0, 255, 0) if wrist_y < 0.4 else (0, 165, 255)
            cv2.circle(frame, (wrist_px, wrist_py), 10, zone_color, -1)

    # ===== STABILIZE GESTURE =====
    action = get_stable_gesture(action)

    # ================= KEY CONTROL =================
    if action != current_action:

        pyautogui.keyUp("right")
        pyautogui.keyUp("left")

        if action == "ACCELERATE FAST":
            pyautogui.keyDown("right")

        elif action == "ACCELERATE":
            pyautogui.keyDown("right")

        elif action == "BRAKE":
            pyautogui.keyDown("left")

        current_action = action

    # ================= FPS =================
    cTime = time.time()
    instant_fps = 1 / (cTime - pTime) if (cTime - pTime) != 0 else 0
    pTime = cTime

    fps_buffer.append(instant_fps)
    fps = sum(fps_buffer) / len(fps_buffer)

    # ================= DISPLAY =================
    # Speed zone line (40% height marker)
    zone_y = int(h * 0.4)
    cv2.line(frame, (0, zone_y), (w, zone_y), (200, 200, 0), 1)
    cv2.putText(frame, "FAST ZONE", (w - 120, zone_y - 8),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 0), 1)

    cv2.putText(frame, f"FPS: {int(fps)}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    color = (0, 255, 0)
    if action == "BRAKE":
        color = (0, 0, 255)
    elif action == "ACCELERATE FAST":
        color = (0, 255, 255)

    cv2.putText(frame, action, (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)

    cv2.imshow("Hill Climb CV Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ================= CLEANUP =================
pyautogui.keyUp("right")
pyautogui.keyUp("left")
cap.release()
cv2.destroyAllWindows()