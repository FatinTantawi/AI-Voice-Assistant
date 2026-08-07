import os
import whisper
import sounddevice as sd
from scipy.io.wavfile import write
from cohere import ClientV2
from gtts import gTTS

duration = 5
sample_rate = 16000

print("Speak now...")

audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16"
)

sd.wait()

write("question.wav", sample_rate, audio)

model = whisper.load_model("base")

result = model.transcribe("question.wav")
user_text = result["text"]

print("You:", user_text)

co = ClientV2(api_key="YOUR_API_KEY")

response = co.chat(
    model="command-a-03-2025",
    messages=[
        {
            "role": "system",
            "content": "Answer in one short sentence only."
        },
        {
            "role": "user",
            "content": user_text
        }
    ]
)

reply = response.message.content[0].text

print("AI:", reply)

tts = gTTS(text=reply, lang="en")
tts.save("output.mp3")

os.system("afplay output.mp3")