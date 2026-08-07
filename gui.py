import os
import threading
import tkinter as tk
from tkinter import messagebox

import sounddevice as sd
import whisper
from cohere import ClientV2
from gtts import gTTS
from scipy.io.wavfile import write

API_KEY = "YOUR_API_KEY"
DURATION = 5
SAMPLE_RATE = 16000

model = whisper.load_model("base")
co = ClientV2(api_key=API_KEY)


def record_and_answer():
    try:
        record_button.config(state="disabled")
        status_label.config(text="Speak now...")

        audio = sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16"
        )

        sd.wait()
        write("question.wav", SAMPLE_RATE, audio)

        status_label.config(text="Converting speech to text...")

        result = model.transcribe("question.wav")
        user_text = result["text"].strip()

        user_label.config(text=f"You: {user_text}")

        if not user_text:
            status_label.config(text="No speech detected.")
            return

        status_label.config(text="Getting the answer...")

        response = co.chat(
            model="command-a-03-2025",
            messages=[
                {
                    "role": "user",
                    "content": f"{user_text}\nAnswer in one short sentence only."
                }
            ]
        )

        reply = response.message.content[0].text

        answer_label.config(text=f"AI: {reply}")
        status_label.config(text="Playing answer...")

        tts = gTTS(text=reply, lang="en")
        tts.save("output.mp3")

        os.system("afplay output.mp3")

        status_label.config(text="Ready")

    except Exception as error:
        messagebox.showerror("Error", str(error))
        status_label.config(text="An error occurred.")

    finally:
        record_button.config(state="normal")


def start_recording():
    threading.Thread(target=record_and_answer, daemon=True).start()


window = tk.Tk()
window.title("AI Voice Assistant")
window.geometry("600x400")
window.resizable(False, False)

title_label = tk.Label(
    window,
    text="AI Voice Assistant",
    font=("Arial", 24, "bold")
)
title_label.pack(pady=25)

instruction_label = tk.Label(
    window,
    text="Press the button, then ask your question.",
    font=("Arial", 14)
)
instruction_label.pack(pady=10)

record_button = tk.Button(
    window,
    text="Start Recording",
    font=("Arial", 16),
    width=18,
    height=2,
    command=start_recording
)
record_button.pack(pady=20)

status_label = tk.Label(
    window,
    text="Ready",
    font=("Arial", 13)
)
status_label.pack(pady=10)

user_label = tk.Label(
    window,
    text="You:",
    font=("Arial", 13),
    wraplength=550,
    justify="left"
)
user_label.pack(pady=10)

answer_label = tk.Label(
    window,
    text="AI:",
    font=("Arial", 13),
    wraplength=550,
    justify="left"
)
answer_label.pack(pady=10)

window.mainloop()