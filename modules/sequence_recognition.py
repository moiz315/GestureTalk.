import numpy as np
from tensorflow.keras.models import load_model

class SequenceRecognizer:
    def __init__(self, model_path):
        self.model = load_model(model_path)
        self.labels_map = {
            0: "Hello",
            1: "How are you?",
            2: "I am fine",
            3: "Thank you",
            4: "Yes",
            5: "No"
        }
        self.sequence_buffer = []

    def recognize_sequence(self, landmarks):
        if landmarks:
            self.sequence_buffer.append(landmarks)

        if len(self.sequence_buffer) == 30:
            input_data = np.array([self.sequence_buffer])
            prediction = self.model.predict(input_data)
            predicted_index = np.argmax(prediction)
            recognized_sentence = self.labels_map.get(predicted_index, "")
            self.sequence_buffer = []
            return recognized_sentence
        return ""
