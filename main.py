import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio, language="en-in")
        print("You said:", command)
    except:
        speak("Please say that again")
        return ""
    return command.lower()

if __name__ == "__main__":
    speak("Voice command system started")

    while True:
        cmd = take_command()

        if "time" in cmd:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time}")

        elif "open google" in cmd:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif "open youtube" in cmd:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif "exit" in cmd or "stop" in cmd:
            speak("Goodbye")
            break
