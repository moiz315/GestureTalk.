# =======================================================
#  GestureTalk — train/evaluate.py
#
#  Kya karta hai:
#  Har gesture ki alag accuracy dikhata hai
#  Confusion matrix save karta hai
#
#  RUN KARO:
#      cd C:\GestureTalk
#      python train/evaluate.py
# =======================================================

import numpy as np
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
from tensorflow.keras.models import load_model
from sklearn.metrics import classification_report, confusion_matrix

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GESTURES, MODEL_FILE, PROCESSED_DIR

G = "\033[92m"
Y = "\033[93m"
R = "\033[91m"
B = "\033[1m"
X = "\033[0m"


def run():
    print(f"\n{'='*55}")
    print("   GestureTalk — Evaluate Model")
    print(f"{'='*55}")

    # Load model
    if not os.path.exists(MODEL_FILE):
        print(f"{R}[ERROR] Model nahi mila: {MODEL_FILE}{X}")
        print("Pehle: python train/train.py chalao")
        sys.exit(1)

    print(f"\n{B}[1] Loading model...{X}")
    model = load_model(MODEL_FILE)
    print(f"  {G}✓ Model loaded{X}")

    # Load test data
    print(f"\n{B}[2] Loading test data...{X}")
    X_test = np.load(f"{PROCESSED_DIR}/X_test.npy")
    y_test = np.load(f"{PROCESSED_DIR}/y_test.npy")
    print(f"  Test samples: {len(X_test)}")

    # load filenames if available (saved during preprocessing)
    files_test = None
    files_path = os.path.join(PROCESSED_DIR, "files_test.npy")
    if os.path.exists(files_path):
        files_test = np.load(files_path, allow_pickle=True)
        print(f"  Loaded file list for debugging ({len(files_test)} entries)")

    # Predict
    print(f"\n{B}[3] Predicting...{X}")
    y_pred = np.argmax(model.predict(X_test, verbose=0), axis=1)
    acc    = np.mean(y_pred == y_test) * 100

    color = G if acc >= 85 else (Y if acc >= 70 else R)
    print(f"\n  {color}{B}Overall Accuracy: {acc:.2f}%{X}")

    # report misclassified examples (optional)
    if files_test is not None:
        mis = np.where(y_pred != y_test)[0]
        if len(mis) > 0:
            print(f"\n{B}[3] Some misclassified test samples:{X}")
            # show a few
            for idx in mis[:10]:
                actual = GESTURES[y_test[idx]]
                pred   = GESTURES[y_pred[idx]]
                fname  = files_test[idx]
                print(f"    idx={idx} {os.path.basename(fname)} : {actual} → {pred}")
            if len(mis) > 10:
                print(f"    ... and {len(mis)-10} more")

            # also save list to file for manual review
            review_path = "models/misclassified.csv"
            os.makedirs(os.path.dirname(review_path), exist_ok=True)
            with open(review_path, "w") as f:
                f.write("idx,filename,actual,predicted\n")
                for idx in mis:
                    fname = files_test[idx]
                    actual = GESTURES[y_test[idx]]
                    pred   = GESTURES[y_pred[idx]]
                    f.write(f"{idx},{os.path.basename(fname)},{actual},{pred}\n")
            print(f"    (details saved to {review_path})")

    # Per gesture accuracy
    print(f"\n{B}[4] Per-Gesture Accuracy:{X}")
    print(f"  {'Gesture':<22} {'Correct':>8} {'Total':>6} {'Acc':>8}")
    print(f"  {'─'*48}")

    labels = sorted(np.unique(y_test))
    for lid in labels:
        if lid >= len(GESTURES):
            continue
        mask    = y_test == lid
        correct = np.sum(y_pred[mask] == lid)
        total   = np.sum(mask)
        gacc    = correct / total * 100 if total else 0
        c       = G if gacc >= 80 else (Y if gacc >= 60 else R)
        print(f"  {GESTURES[lid]:<22} {correct:>8} {total:>6}  {c}{gacc:>6.1f}%{X}")

    # Classification report
    names = [GESTURES[i] for i in labels if i < len(GESTURES)]
    print(f"\n{B}[5] Classification Report:{X}")
    print(classification_report(y_test, y_pred, labels=labels,
                                target_names=names, zero_division=0))

    # Confusion matrix
    print(f"\n{B}[6] Saving confusion matrix...{X}")
    os.makedirs("models/graphs", exist_ok=True)
    cm = confusion_matrix(y_test, y_pred, labels=labels)

    size = max(8, len(labels))
    plt.figure(figsize=(size, size * 0.8))
    sns.heatmap(cm, annot=True, fmt="d",
                xticklabels=names, yticklabels=names, cmap="Blues")
    plt.title("GestureTalk — Confusion Matrix", fontweight="bold")
    plt.ylabel("Actual")
    plt.xlabel("Predicted")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("models/graphs/confusion_matrix.png", dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  {G}✓ Saved: models/graphs/confusion_matrix.png{X}")

    # Verdict
    print(f"\n{B}{'='*55}{X}")
    if acc >= 85:
        print(f"  {G}{B}✓ Model ready hai! App chalao.{X}")
        print(f"\n  Next: python run.py")
    elif acc >= 70:
        print(f"  {Y}~ Theek hai. Zyada data se improve hoga.{X}")
        print(f"\n  Next: python run.py")
    else:
        print(f"  {R}✗ Accuracy kam hai. Yeh karo:{X}")
        print("    1. Zyada videos use karo (MAX_VIDEOS barhaao)")
        print("    2. Kam gestures rakho (sirf 5-8)")
        print("    3. python train/train.py dobara chalao")
    print()


if __name__ == "__main__":
    run()