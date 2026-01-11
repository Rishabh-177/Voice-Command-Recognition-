import os
import webbrowser

def perform_action(command):
    if command == "yes":
        webbrowser.open("https://google.com")
    elif command == "no":
        print("❌ No action")
    elif command == "go":
        os.system("start notepad")
    elif command == "stop":
        print("🛑 Exit")
