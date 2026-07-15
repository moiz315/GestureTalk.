# =======================================================
#  GestureTalk — config.py
#  Main configuration file for gesture recognition
# =======================================================

# Gestures to recognize (15 total)
GESTURES = [
    "hello",
    "thank you",
    "help",
    "yes",
    "no",
    "water",
    "food",
    "doctor",
    "please",
    "sorry",
    "good",
    "bad",
    "name",
    "where",
    "toilet",
]

# MediaPipe - Hand detection settings
DETECTION_CONFIDENCE = 0.8
TRACKING_CONFIDENCE  = 0.7
CONFIDENCE_THRESHOLD = 0.75

# Training - Model hyperparameters
EPOCHS      = 400
BATCH_SIZE  = 4
TEST_SPLIT  = 0.15
VAL_SPLIT   = 0.15

# Data paths
LANDMARKS_DIR  = "data/landmarks"
PROCESSED_DIR  = "data/processed"
LABELS_FILE    = "data/labels.csv"
MODEL_FILE     = "models/gesture_model.h5"
LABELS_JSON    = "models/gesture_labels.json"
CAMERA_INDEX   = 0

# Computed values
FRAMES_PER_SEQUENCE = 30
FEATURE_SIZE = 63
NUM_CLASSES  = len(GESTURES)
