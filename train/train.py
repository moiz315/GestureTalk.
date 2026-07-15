# =======================================================
#  GestureTalk — train/train.py  (v2 — improved)
#
#  RUN KARO:
#      cd D:\Uet_Intern\GestureTalk
#      python train/train.py
# =======================================================

import numpy as np
import os, sys, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout, BatchNormalization
    from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
    from tensorflow.keras.utils import to_categorical
    import tensorflow as tf
except ImportError:
    from keras.models import Sequential
    from keras.layers import LSTM, Dense, Dropout, BatchNormalization
    from keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
    from keras.utils import to_categorical
    import tensorflow as tf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (
    GESTURES, PROCESSED_DIR, MODEL_FILE, LABELS_JSON,
    FRAMES_PER_SEQUENCE, FEATURE_SIZE, BATCH_SIZE
)

GRN = "\033[92m"
YLW = "\033[93m"
RED = "\033[91m"
BLD = "\033[1m"
RST = "\033[0m"

# Augmented data ke saath zyada epochs dena sahi hai
EPOCHS = 200  # Increased for better convergence with small dataset


def load_data():
    print(f"\n{BLD}[1] Loading data...{RST}")

    needed = ["X_train","X_val","X_test","y_train","y_val","y_test"]
    for n in needed:
        if not os.path.exists(f"{PROCESSED_DIR}/{n}.npy"):
            print(f"{RED}[ERROR] {n}.npy nahi mila!{RST}")
            print("Pehle: python train/preprocess.py chalao")
            sys.exit(1)

    X_train = np.load(f"{PROCESSED_DIR}/X_train.npy")
    X_val   = np.load(f"{PROCESSED_DIR}/X_val.npy")
    X_test  = np.load(f"{PROCESSED_DIR}/X_test.npy")
    y_train = np.load(f"{PROCESSED_DIR}/y_train.npy")
    y_val   = np.load(f"{PROCESSED_DIR}/y_val.npy")
    y_test  = np.load(f"{PROCESSED_DIR}/y_test.npy")

    classes = len(np.unique(y_train))
    print(f"  Train   : {len(X_train)} samples  ← augmented")
    print(f"  Val     : {len(X_val)} samples")
    print(f"  Test    : {len(X_test)} samples")
    print(f"  Classes : {classes}")

    y_train_cat = to_categorical(y_train, classes)
    y_val_cat   = to_categorical(y_val,   classes)
    y_test_cat  = to_categorical(y_test,  classes)

    return X_train, X_val, X_test, y_train_cat, y_val_cat, y_test_cat, y_test, classes


def build_model(classes):
    print(f"\n{BLD}[2] Building model...{RST}")

    model = Sequential([
        # Layer 1 - More aggressive regularization for small dataset
        LSTM(64, return_sequences=True,
             input_shape=(FRAMES_PER_SEQUENCE, FEATURE_SIZE)),
        BatchNormalization(),
        Dropout(0.4),

        # Layer 2
        LSTM(128, return_sequences=True),
        BatchNormalization(),
        Dropout(0.4),

        # Layer 3
        LSTM(64, return_sequences=False),
        BatchNormalization(),
        Dropout(0.4),

        # Dense layers with more dropout
        Dense(64, activation="relu"),
        Dropout(0.3),
        Dense(32, activation="relu"),
        Dropout(0.3),

        # Output
        Dense(classes, activation="softmax")
    ])

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001),  # Lower LR = better accuracy
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )

    model.summary()
    return model


def train_model(model, X_train, y_train, X_val, y_val):
    print(f"\n{BLD}[3] Training...{RST}")
    print(f"  Epochs     : {EPOCHS}")
    print(f"  Batch size : {BATCH_SIZE}\n")

    os.makedirs(os.path.dirname(MODEL_FILE), exist_ok=True)

    callbacks = [
        ModelCheckpoint(
            MODEL_FILE, monitor="val_accuracy",
            save_best_only=True, verbose=0
        ),
        EarlyStopping(
            monitor="val_accuracy",
            patience=30,
            restore_best_weights=True,
            verbose=0
        ),
        ReduceLROnPlateau(
            monitor="val_loss",
            factor=0.5, patience=7,
            min_lr=1e-7, verbose=0
        )
    ]

    history = model.fit(
        X_train, y_train,
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        validation_data=(X_val, y_val),
        callbacks=callbacks,
        verbose=2
    )
    return history


def save_graph(history):
    print(f"\n{BLD}[5] Saving graph...{RST}")
    os.makedirs("models/graphs", exist_ok=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    ax1.plot(history.history["accuracy"],     label="Train", color="blue")
    ax1.plot(history.history["val_accuracy"], label="Val",   color="orange")
    ax1.set_title("Accuracy per Epoch")
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Accuracy")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.plot(history.history["loss"],     label="Train", color="blue")
    ax2.plot(history.history["val_loss"], label="Val",   color="orange")
    ax2.set_title("Loss per Epoch")
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Loss")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("models/graphs/training.png", dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  {GRN}✓ Graph: models/graphs/training.png{RST}")


def run():
    print(f"\n{'='*55}")
    print("   GestureTalk — Train Model (v2)")
    print(f"{'='*55}")

    X_train, X_val, X_test, y_train, y_val, y_test_cat, y_test_raw, classes = load_data()
    model   = build_model(classes)
    history = train_model(model, X_train, y_train, X_val, y_val)

    # Test
    print(f"\n{BLD}[4] Testing...{RST}")
    loss, acc = model.evaluate(X_test, y_test_cat, verbose=0)
    print(f"\n  {GRN}{BLD}Test Accuracy : {acc*100:.2f}%{RST}")
    print(f"  Test Loss     : {loss:.4f}")

    save_graph(history)

    # Save labels
    os.makedirs("models", exist_ok=True)
    with open(LABELS_JSON, "w") as f:
        json.dump(GESTURES, f, indent=2)
    print(f"  {GRN}✓ Labels: {LABELS_JSON}{RST}")

    print(f"\n{BLD}{'='*55}")
    print(f"  {GRN}✓ Done! Accuracy: {acc*100:.2f}%{RST}")
    print(f"{'='*55}{RST}")
    print(f"\n  Next: python train/evaluate.py\n")


if __name__ == "__main__":
    run()