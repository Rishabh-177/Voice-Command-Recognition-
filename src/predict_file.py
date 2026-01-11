import numpy as np
import librosa
from tensorflow.keras.models import load_model

labels = ["yes", "no", "stop", "go"]

def extract_features(file):
    audio, sr = librosa.load(file, sr=22050)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=40)
    return np.mean(mfcc.T, axis=0)

model = load_model("../model/voice_model.h5")

file = "../test.wav"   # apni audio file
features = extract_features(file)

prediction = model.predict(np.array([features]))
print("Predicted Command:", labels[np.argmax(prediction)])
