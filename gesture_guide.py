"""
GestureTalk - Gesture Guide & Video Viewer
Shows you what each gesture looks like from your dataset
"""

import os
import json
import numpy as np
import cv2
from pathlib import Path

# Colors
C_GREEN = (0, 220, 80)
C_RED = (30, 30, 220)
C_YELLOW = (0, 200, 220)
C_WHITE = (255, 255, 255)
C_BLACK = (0, 0, 0)

LANDMARKS_DIR = "data/landmarks"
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

def show_gesture_guide():
    """Display gesture information with video counts"""
    print("\n" + "="*70)
    print("  GestureTalk - GESTURE GUIDE (15 Gestures)")
    print("="*70)
    print("\nYou have dataset with these gestures:\n")
    
    total_videos = 0
    gesture_info = []
    
    for idx, gesture in enumerate(GESTURES, 1):
        path = os.path.join(LANDMARKS_DIR, gesture)
        if os.path.exists(path):
            count = len([f for f in os.listdir(path) if f.endswith('.npy')])
            total_videos += count
            gesture_info.append((idx, gesture, count))
            
            status = "✓ GOOD" if count >= 15 else "⚠ WEAK (need more videos)"
            print(f"{idx:2d}. {gesture.upper():<15} → {count:2d} videos  {status}")
    
    print("\n" + "-"*70)
    print(f"TOTAL: {total_videos} videos across 15 gestures")
    print("-"*70)
    
    return gesture_info

def show_gesture_descriptions():
    """Show what each gesture means"""
    print("\n" + "="*70)
    print("  WHAT EACH GESTURE MEANS (Description)")
    print("="*70 + "\n")
    
    descriptions = {
        "hello": "Wave hand side to side (greeting)",
        "thank you": "Put both hands on chest and move forward",
        "help": "Raise hand up or cross both hands",
        "yes": "Nod head or move hand up-down",
        "no": "Shake hand left-right or wave hand negatively",
        "water": "Show glass/cup sign with hands or pinch fingers",
        "food": "Point to mouth or pretend eating",
        "doctor": "Extend arm like checking blood pressure",
        "please": "Put hand on chest (respectfully ask)",
        "sorry": "Put hand on chest or bow slightly",
        "good": "Thumbs up or show OK sign",
        "bad": "Thumbs down or shake hand negatively",
        "name": "Point to yourself or spell in air",
        "where": "Look around or point in direction",
        "toilet": "Point downward or indicate bathroom",
    }
    
    for idx, gesture in enumerate(GESTURES, 1):
        desc = descriptions.get(gesture, "Unknown gesture")
        print(f"{idx:2d}. {gesture.upper():<15} → {desc}")
    
    print("\n" + "="*70)

def visualize_landmarks(gesture_name, sample_idx=0):
    """Visualize landmarks from a gesture sample"""
    npy_dir = os.path.join(LANDMARKS_DIR, gesture_name)
    
    if not os.path.exists(npy_dir):
        print(f"[ERROR] Gesture folder not found: {npy_dir}")
        return
    
    npy_files = sorted([f for f in os.listdir(npy_dir) if f.endswith('.npy')])
    
    if not npy_files or sample_idx >= len(npy_files):
        print(f"[ERROR] Sample {sample_idx} not found for {gesture_name}")
        return
    
    # Load landmark sequence
    landmarks = np.load(os.path.join(npy_dir, npy_files[sample_idx]))
    print(f"\n[OK] Loaded {gesture_name} - {npy_files[sample_idx]}")
    print(f"     Shape: {landmarks.shape} (frames × features)")
    print(f"     Total frames: {landmarks.shape[0]}")

def create_landmark_stats():
    """Analyze all landmarks and create statistics"""
    print("\n" + "="*70)
    print("  DATASET STATISTICS")
    print("="*70 + "\n")
    
    stats = []
    
    for gesture in GESTURES:
        path = os.path.join(LANDMARKS_DIR, gesture)
        if not os.path.exists(path):
            continue
        
        files = [f for f in os.listdir(path) if f.endswith('.npy')]
        count = len(files)
        
        # Check frame consistency
        frame_counts = []
        for file in files:
            try:
                data = np.load(os.path.join(path, file))
                frame_counts.append(data.shape[0])
            except:
                pass
        
        avg_frames = np.mean(frame_counts) if frame_counts else 0
        min_frames = np.min(frame_counts) if frame_counts else 0
        max_frames = np.max(frame_counts) if frame_counts else 0
        
        stats.append({
            'gesture': gesture,
            'count': count,
            'avg_frames': avg_frames,
            'min_frames': min_frames,
            'max_frames': max_frames,
        })
    
    # Print stats
    print(f"{'Gesture':<15} {'Videos':>8} {'Avg Frames':>12} {'Min':>6} {'Max':>6}")
    print("-" * 70)
    
    for stat in stats:
        print(f"{stat['gesture']:<15} {stat['count']:>8} {stat['avg_frames']:>12.1f} {stat['min_frames']:>6.0f} {stat['max_frames']:>6.0f}")
    
    print("\n" + "="*70)

def main():
    print("\nGestureTalk - Gesture Analysis Tool")
    print("by GitHub Copilot - Gesture Recognition System\n")
    
    while True:
        print("\nOptions:")
        print("1. Show gesture guide with video counts")
        print("2. Show gesture descriptions (what each means)")
        print("3. Show dataset statistics")
        print("4. View a sample (e.g., 'hello 0' for first hello video)")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            show_gesture_guide()
        
        elif choice == "2":
            show_gesture_descriptions()
        
        elif choice == "3":
            create_landmark_stats()
        
        elif choice == "4":
            gesture = input("Enter gesture name (e.g., 'hello'): ").strip().lower()
            try:
                idx = input("Enter video index (0-based, default 0): ").strip()
                idx = int(idx) if idx else 0
                visualize_landmarks(gesture, idx)
            except ValueError:
                print("[ERROR] Invalid input")
        
        elif choice == "5":
            print("\nGoodbye!")
            break
        
        else:
            print("[ERROR] Invalid option")

if __name__ == "__main__":
    main()
