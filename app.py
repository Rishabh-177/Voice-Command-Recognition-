import tkinter as tk
import os

def start():
    os.system("python live_assistant.py")

root = tk.Tk()
root.title("Voice Assistant")

btn = tk.Button(root, text="🎤 Start Voice Assistant", font=("Arial", 16), command=start)
btn.pack(padx=40, pady=40)

root.mainloop()
