import speech_recognition as sr
import librosa
import numpy as np
from tensorflow.keras.models import load_model

LABELS = ["yes", "no", "stop", "go"]
model = load_model("model/model.h5")

def extract_mfcc(audio):
    mfcc = librosa.feature.mfcc(y=audio, sr=16000, n_mfcc=40)
    return np.mean(mfcc.T, axis=0)

r = sr.Recognizer()

with sr.Microphone() as source:
    print("🎤 Speak now...")
    audio = r.listen(source)

wav_data = np.frombuffer(audio.get_wav_data(), np.int16).astype(np.float32)
features = extract_mfcc(wav_data)
prediction = model.predict(np.expand_dims(features, axis=0))

print("🧠 Command:", LABELS[np.argmax(prediction)])
