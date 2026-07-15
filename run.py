"""
GestureTalk - Live Gesture Verification (cleaned)
Entry point for the application (gesture -> text). Speech features removed.
"""

import cv2
import numpy as np
import os, sys, json, time

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
import mediapipe as mp

try:
    from tensorflow.keras.models import load_model
except ImportError:
    from keras.models import load_model

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import (
    FRAMES_PER_SEQUENCE, FEATURE_SIZE,
    MODEL_FILE, LABELS_JSON,
    DETECTION_CONFIDENCE, TRACKING_CONFIDENCE,
    CONFIDENCE_THRESHOLD, CAMERA_INDEX
)

# Colors
C_GREEN  = (0,   220,  80)
C_RED    = (30,   30, 220)
C_WHITE  = (255, 255, 255)
C_BLACK  = (0,     0,   0)
C_GRAY   = (80,   80,  80)
C_YELLOW = (0,   200, 220)
C_DARK   = (20,   20,  20)
C_BLUE   = (200,  80,   0)

mp_hands  = mp.solutions.hands
mp_draw   = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles


def load_resources():
    if not os.path.exists(MODEL_FILE):
        print(f"[ERROR] Model nahi mila: {MODEL_FILE}")
        print("Pehle: python train/train.py chalao")
        sys.exit(1)

    model  = load_model(MODEL_FILE, compile=False)
    labels = json.load(open(LABELS_JSON)) if os.path.exists(LABELS_JSON) else []

    mean = 0.0
    std  = 1.0
    if os.path.exists("data/processed/norm_mean.npy"):
        mean = float(np.load("data/processed/norm_mean.npy")[0])
        std  = float(np.load("data/processed/norm_std.npy")[0])

    print(f"[OK] Model loaded — {len(labels)} gestures")
    return model, labels, mean, std


def get_keypoints(frame, detector):
    """Extract hand landmarks"""
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    rgb.flags.writeable = False
    res = detector.process(rgb)
    rgb.flags.writeable = True

    if res.multi_hand_landmarks:
        hand = res.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(
            frame, hand, mp_hands.HAND_CONNECTIONS,
            mp_styles.get_default_hand_landmarks_style(),
            mp_styles.get_default_hand_connections_style()
        )
        kp = np.array([[lm.x, lm.y, lm.z]
                        for lm in hand.landmark]).flatten()
        return kp, True

    return np.zeros(FEATURE_SIZE), False


def predict(sequence, model, labels, mean, std):
    """Make prediction"""
    arr  = (np.array(sequence, dtype=np.float32) - mean) / std
    arr  = np.expand_dims(arr, 0)
    pred = model.predict(arr, verbose=0)[0]

    top3_idx = np.argsort(pred)[::-1][:3]
    top3 = [(labels[i] if i < len(labels) else f"?{i}",
             float(pred[i])) for i in top3_idx]

    return top3[0][0], top3[0][1], top3


def draw_verification_ui(frame, state):
    """Draw verification interface"""
    h, w = frame.shape[:2]

    # Header
    cv2.rectangle(frame, (0, 0), (w, 60), C_DARK, -1)
    cv2.putText(frame, "GestureTalk", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, C_GREEN, 2)

    # Main detection area (left side)
    cv2.rectangle(frame, (10, 80), (w//2 - 10, h - 10), C_GRAY, 1)
    
    detected = state["gesture"]
    conf = state["confidence"]
    
    if detected:
        color = C_GREEN if conf >= CONFIDENCE_THRESHOLD else C_YELLOW
        
        # Gesture name - large
        cv2.putText(frame, f"DETECTED:", (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, C_WHITE, 2)
        cv2.putText(frame, detected.upper(), (20, 170),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, color, 3)
        
        # Confidence percentage
        cv2.putText(frame, f"Confidence: {conf*100:.1f}%", (20, 220),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        # Confidence bar
        bar_width = 300
        bar_fill = int(bar_width * conf)
        cv2.rectangle(frame, (20, 240), (20 + bar_width, 260), (40, 40, 40), -1)
        cv2.rectangle(frame, (20, 240), (20 + bar_fill, 260), color, -1)
        
        # Status
        if conf >= CONFIDENCE_THRESHOLD:
            cv2.putText(frame, "✓ RECOGNIZED", (20, 300),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, C_GREEN, 2)
        else:
            cv2.putText(frame, "⚠ LOW CONFIDENCE", (20, 300),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, C_YELLOW, 2)
    else:
        cv2.putText(frame, "Collecting frames...", (20, 200),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, C_GRAY, 2)
        collected = state["collected"]
        cv2.putText(frame, f"{collected}/{FRAMES_PER_SEQUENCE}", (20, 250),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, C_YELLOW, 2)

    # Top 3 predictions (right side)
    cv2.rectangle(frame, (w//2 + 10, 80), (w - 10, h - 10), C_GRAY, 1)
    cv2.putText(frame, "Top Predictions:", (w//2 + 20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, C_WHITE, 2)
    
    for i, (gg, cc) in enumerate(state["top3"]):
        yy = 160 + i * 70
        c2 = C_GREEN if i == 0 else C_GRAY
        
        # Gesture name
        cv2.putText(frame, f"{i+1}. {gg.upper()}", (w//2 + 20, yy),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, c2, 2)
        
        # Percentage
        cv2.putText(frame, f"{cc*100:.1f}%", (w//2 + 20, yy + 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, c2, 1)
        
        # Confidence bar
        bw = int(150 * cc)
        cv2.rectangle(frame, (w//2 + 20, yy + 38), (w//2 + 170, yy + 48), (40, 40, 40), -1)
        cv2.rectangle(frame, (w//2 + 20, yy + 38), (w//2 + 20 + bw, yy + 48), c2, -1)

    # Bottom info
    cv2.rectangle(frame, (0, h - 50), (w, h), C_DARK, -1)
    cv2.putText(frame, "Show gesture for 3-5 seconds. Q=Quit | Threshold=" + f"{CONFIDENCE_THRESHOLD*100:.0f}%",
                (10, h - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, C_GRAY, 1)

    return frame


def run_verification():
    print("\n" + "="*60)
    print("  GestureTalk")
    print("="*60)
    print("\nThis mode helps you verify gesture recognition.\n")
    print("  Instructions:")
    print("  1. Show gesture for 3-5 seconds steadily")
    print("  2. Wait for detection (5-8 seconds)")
    print("  3. Check if correct prediction in 'Top Predictions'")
    print("  4. Q to quit\n")

    model, labels, mean, std = load_resources()

    detector = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=DETECTION_CONFIDENCE,
        min_tracking_confidence=TRACKING_CONFIDENCE
    )

    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print(f"[ERROR] Camera {CAMERA_INDEX} nahi khuli!")
        sys.exit(1)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH,  1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    cap.set(cv2.CAP_PROP_FPS,          30)
    cap.set(cv2.CAP_PROP_BUFFERSIZE,   1)

    print("  Camera ready!\n")

    sequence      = []
    last_gesture  = ""
    last_pred_t   = 0
    threshold     = CONFIDENCE_THRESHOLD
    
    cur_gesture   = ""
    cur_conf      = 0.0
    cur_top3      = []

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)

        # Get keypoints
        kp, hand_ok = get_keypoints(frame, detector)

        # Sequence update
        if hand_ok:
            sequence.append(kp)
            if len(sequence) > FRAMES_PER_SEQUENCE:
                sequence = sequence[-FRAMES_PER_SEQUENCE:]
        else:
            sequence = []

        # Predict
        if len(sequence) == FRAMES_PER_SEQUENCE and hand_ok:
            now = time.time()
            if now - last_pred_t > 0.5:  # Check every 0.5 seconds
                last_pred_t = now
                g, c, top3  = predict(sequence, model, labels, mean, std)

                cur_gesture = g
                cur_conf    = c
                cur_top3    = top3

                if c >= threshold:
                    ts = time.strftime("%H:%M:%S")
                    print(f"  [{ts}] ✓ {g.upper():<20} Confidence: {c*100:.1f}%")
                else:
                    ts = time.strftime("%H:%M:%S")
                    print(f"  [{ts}] ⚠ {g.upper():<20} Confidence: {c*100:.1f}% (LOW)")

        # Draw
        state = {
            "gesture":    cur_gesture,
            "confidence": cur_conf,
            "top3":       cur_top3,
            "collected":  len(sequence),
        }
        frame = draw_verification_ui(frame, state)

        cv2.imshow("GestureTalk", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            print("\n  Goodbye!")
            break

    cap.release()
    cv2.destroyAllWindows()
    detector.close()


if __name__ == "__main__":
    run_verification()
