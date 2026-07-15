# =======================================================
#  GestureTalk — train/preprocess.py  (v2 — with augmentation)
#
#  USAGE:
#      cd D:\Uet_Intern\GestureTalk
#      python train/preprocess.py
# =======================================================

import numpy as np
import os, sys
from sklearn.model_selection import train_test_split

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (
    GESTURES, LANDMARKS_DIR, PROCESSED_DIR,
    FRAMES_PER_SEQUENCE, FEATURE_SIZE,
    TEST_SPLIT, VAL_SPLIT
)

GRN = "\033[92m"
YLW = "\033[93m"
RED = "\033[91m"
BLD = "\033[1m"
RST = "\033[0m"

# ── Augmentation settings ─────────────────────────────────────
AUGMENT_TIMES = 16   # Make 16 new samples from each sequence
                      # 232 × 16 = ~3712 total samples (2x more data = better accuracy!)


def augment_sequence(seq):
    """
    Create 8 augmented versions of a sequence.
    These are realistic variations that mimic real-life changes.
    """
    augmented = []

    # 1. Original — as is
    augmented.append(seq.copy())

    # 2. Gaussian noise — add some random jitter
    noisy = seq + np.random.normal(0, 0.01, seq.shape)
    augmented.append(noisy)

    # 3. Time shift — shift sequence forward/backward
    shift = np.random.randint(1, 4)
    shifted = np.roll(seq, shift, axis=0)
    augmented.append(shifted)

    # 4. Scale — make hand slightly larger or smaller
    scale = np.random.uniform(0.9, 1.1)
    augmented.append(seq * scale)

    # 5. Mirror (flip X axis) — other hand
    mirrored = seq.copy()
    # Flip X coordinates (index 0, 3, 6... = x values)
    for i in range(0, FEATURE_SIZE, 3):
        mirrored[:, i] = 1.0 - mirrored[:, i]
    augmented.append(mirrored)

    # 6. Noise + Scale combined
    combo1 = seq * np.random.uniform(0.92, 1.08)
    combo1 += np.random.normal(0, 0.008, seq.shape)
    augmented.append(combo1)

    # 7. Slight time stretch — frames a bit faster
    indices = np.linspace(0, FRAMES_PER_SEQUENCE - 1,
                          FRAMES_PER_SEQUENCE, dtype=int)
    indices = np.clip(indices + np.random.randint(-1, 2,
                      FRAMES_PER_SEQUENCE), 0, FRAMES_PER_SEQUENCE - 1)
    augmented.append(seq[indices])

    # 8. Noise + Mirror combined
    combo2 = mirrored + np.random.normal(0, 0.007, seq.shape)
    augmented.append(combo2)

    return augmented[:AUGMENT_TIMES]


def load_all():
    print(f"\n{BLD}[1] Loading landmarks...{RST}")

    all_X      = []
    all_y      = []
    all_files  = []  # track original file paths for debugging
    skipped = 0

    for label_id, gesture in enumerate(GESTURES):
        folder = os.path.join(LANDMARKS_DIR, gesture.replace(" ", "_").lower())

        if not os.path.exists(folder):
            print(f"  {YLW}Skip: {gesture} (folder not found){RST}")
            continue

        files = [f for f in os.listdir(folder) if f.endswith(".npy")]
        count = 0

        for f in files:
            path = os.path.join(folder, f)
            try:
                arr = np.load(path)
                if arr.shape == (FRAMES_PER_SEQUENCE, FEATURE_SIZE):
                    all_X.append(arr)
                    all_y.append(label_id)
                    all_files.append(path)
                    count += 1
                else:
                    skipped += 1
            except Exception:
                skipped += 1

        print(f"  {gesture:<22} → {count} sequences loaded")

    if len(all_X) == 0:
        print(f"\n{RED}[ERROR] No data found!{RST}")
        sys.exit(1)

    data_X = np.array(all_X, dtype=np.float32)
    data_y = np.array(all_y, dtype=np.int32)
    data_files = np.array(all_files, dtype=object)

    print(f"\n  Original : {len(data_X)} sequences")
    print(f"  Skipped  : {skipped}")

    return data_X, data_y, data_files


def augment_data(data_X, data_y, data_files):
    """
    Augment only the training data — not test/val.
    Split first, then augment.
    """
    print(f"\n{BLD}[2] Splitting BEFORE augmentation...{RST}")
    print(f"  (Important: test/val data will not be augmented){RST}")

    X_train, X_temp, y_train, y_temp, files_train, files_temp = train_test_split(
        data_X, data_y, data_files,
        test_size=(TEST_SPLIT + VAL_SPLIT),
        random_state=42,
        stratify=data_y
    )
    val_ratio = VAL_SPLIT / (TEST_SPLIT + VAL_SPLIT)
    X_val, X_test, y_val, y_test, files_val, files_test = train_test_split(
        X_temp, y_temp, files_temp,
        test_size=(1 - val_ratio),
        random_state=42,
        stratify=y_temp
    )

    print(f"  Train (before aug) : {len(X_train)}")
    print(f"  Val                : {len(X_val)}")
    print(f"  Test               : {len(X_test)}")

    # Now augment only the training data
    print(f"\n{BLD}[3] Augmenting training data...{RST}")
    print(f"  Each sequence → {AUGMENT_TIMES} versions")

    aug_X = []
    aug_y = []

    for i in range(len(X_train)):
        versions = augment_sequence(X_train[i])
        for v in versions:
            aug_X.append(v)
            aug_y.append(y_train[i])

    X_train_aug = np.array(aug_X, dtype=np.float32)
    y_train_aug = np.array(aug_y, dtype=np.int32)

    # Shuffle
    idx = np.random.permutation(len(X_train_aug))
    X_train_aug = X_train_aug[idx]
    y_train_aug = y_train_aug[idx]

    print(f"  Train (after aug)  : {len(X_train_aug)}")

    # Per gesture count
    print(f"\n  Per gesture after augmentation:")
    for label_id, gesture in enumerate(GESTURES):
        count = np.sum(y_train_aug == label_id)
        print(f"    {gesture:<22} → {count} samples")

    # include validation and test filenames for later debugging
    return X_train_aug, X_val, X_test, y_train_aug, y_val, y_test, files_val, files_test


def normalize(X_train, X_val, X_test):
    print(f"\n{BLD}[4] Normalizing...{RST}")

    mean = X_train.mean()
    std  = X_train.std()
    if std == 0:
        std = 1.0

    X_train = (X_train - mean) / std
    X_val   = (X_val   - mean) / std
    X_test  = (X_test  - mean) / std

    print(f"  Mean : {mean:.4f}")
    print(f"  Std  : {std:.4f}")

    return X_train, X_val, X_test, mean, std


def save_all(X_train, X_val, X_test, y_train, y_val, y_test, mean, std,
             files_val=None, files_test=None):
    print(f"\n{BLD}[5] Saving...{RST}")

    os.makedirs(PROCESSED_DIR, exist_ok=True)

    np.save(f"{PROCESSED_DIR}/X_train.npy",   X_train)
    np.save(f"{PROCESSED_DIR}/X_val.npy",     X_val)
    np.save(f"{PROCESSED_DIR}/X_test.npy",    X_test)
    np.save(f"{PROCESSED_DIR}/y_train.npy",   y_train)
    np.save(f"{PROCESSED_DIR}/y_val.npy",     y_val)
    np.save(f"{PROCESSED_DIR}/y_test.npy",    y_test)
    np.save(f"{PROCESSED_DIR}/norm_mean.npy", [mean])
    np.save(f"{PROCESSED_DIR}/norm_std.npy",  [std])

    # save file lists for debugging
    if files_val is not None:
        np.save(f"{PROCESSED_DIR}/files_val.npy", files_val)
    if files_test is not None:
        np.save(f"{PROCESSED_DIR}/files_test.npy", files_test)

    print(f"  {GRN}✓ Saved to: {PROCESSED_DIR}/{RST}")
    print(f"    X_train → {X_train.shape}")
    print(f"    X_val   → {X_val.shape}")
    print(f"    X_test  → {X_test.shape}")


def run():
    print(f"\n{'='*55}")
    print("   GestureTalk — Preprocess + Augment Data")
    print(f"{'='*55}")

    data_X, data_y, data_files = load_all()
    X_train, X_val, X_test, y_train, y_val, y_test, files_val, files_test = \
        augment_data(data_X, data_y, data_files)
    X_train, X_val, X_test, mean, std               = normalize(X_train, X_val, X_test)
    save_all(X_train, X_val, X_test, y_train, y_val, y_test, \
             mean, std, files_val, files_test)

    print(f"\n{BLD}{'='*55}")
    print(f"  {GRN}✓ Done!{RST}")
    print(f"  Training samples : {len(X_train)}")
    print(f"  Val samples      : {len(X_val)}")
    print(f"  Test samples     : {len(X_test)}")
    print(f"{'='*55}{RST}")
    print(f"\n  Next: python train/train.py\n")


if __name__ == "__main__":
    run()