from actions import perform_action
import speech_recognition as sr
import librosa
import numpy as np
from tensorflow.keras.models import load_model
import os

LABELS = ["yes", "no", "stop", "go"]
model = load_model("model/model.h5")

def extract_mfcc(audio):
    mfcc = librosa.feature.mfcc(y=audio, sr=16000, n_mfcc=40)
    return np.mean(mfcc.T, axis=0)

r = sr.Recognizer()
mic = sr.Microphone()

print("🎤 Voice Assistant Started (Say 'stop' to exit)")

while True:
    with mic as source:
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    wav = np.frombuffer(audio.get_wav_data(), np.int16).astype(np.float32)
    features = extract_mfcc(wav)

    pred = model.predict(np.expand_dims(features, axis=0))
    command = LABELS[np.argmax(pred)]

    print("🧠 Command:", command)

    if command == "stop":
        print("🛑 Assistant Stopped")
        break
