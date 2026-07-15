# GestureTalk

✨ GestureTalk is a real-time hand gesture recognition application that turns hand movements into live text predictions. It uses OpenCV, MediaPipe, and a trained gesture sequence model for fast webcam feedback.

---

## 🚀 What it does

- Detects hand gestures in real time via webcam
- Predicts the gesture and shows confidence scores
- Displays the top gesture suggestions on-screen
- Uses a clean OpenCV UI for instant verification
- Includes tools for training and evaluating the model

## 🧠 Technologies

- Python
- TensorFlow / Keras
- OpenCV
- MediaPipe
- NumPy
- scikit-learn
- Matplotlib
- Seaborn

## 📁 Project Structure

- `run.py` — main application entry point
- `config.py` — configuration and model settings
- `train/` — preprocessing, training, and evaluation scripts
- `data/` — gesture landmarks and processed datasets
- `models/` — trained model and label metadata
- `gesture_guide.py` — gesture reference guide
- `gesture_confusion_guide.py` — gesture confusion helper
- `gesture_practice_guide.py` — gesture practice instructions
- `requirements.txt` — Python dependencies
- `.gitignore` — ignored files for Git

## 🛠️ Installation

Clone the repository and run the project:

```bash
git https://github.com/moiz315/GestureTalk..git
cd GestureTalk.
python -m venv venv
venv\Scripts\activate    # Windows
# or: source venv/bin/activate  # macOS / Linux
pip install -r requirements.txt
python run.py
```

If the folder name is different on your machine, use that folder name in the `cd` command.

## 🎯 Requirements

- Python 3.9 or newer
- Webcam

## ▶️ Usage

Run the main application:

```bash
python run.py
```

Then show one of the trained gestures to the webcam and watch the prediction. Press `Q` to quit.

## 🧪 Training and Evaluation

To retrain the model or review performance:

```bash
python train/preprocess.py
python train/train.py
python train/evaluate.py
```

## 📝 Notes

- Speech support has been removed.
- `run.py` is the main application entry point.
- The app title now shows `GestureTalk`.

## 🌟 Future Improvements

- Add an inference-only mode for faster deployment
- Expose predictions through an API
- Improve gesture coverage and recognition accuracy
- Add mobile or web support

