# AI Voice Assistant

## Description

This project is an AI Voice Assistant built with Python. The assistant records the user's voice through the microphone, converts speech into text using OpenAI Whisper, sends the text to Cohere to generate an AI response, and converts the response back into speech using Google Text-to-Speech (gTTS).

## Features

- Record voice from the microphone
- Convert speech to text using OpenAI Whisper
- Generate AI responses using Cohere
- Convert text to speech using gTTS
- Play the generated voice response automatically

## Technologies Used

- Python
- OpenAI Whisper
- Cohere API
- gTTS
- SoundDevice
- SciPy
- Torch
- FFmpeg

## Project Structure

```text
ai-voice-assistant/
│── main.py
│── requirements.txt
│── README.md
│── question.wav
└── output.mp3
```

## Installation

Install the required libraries:

```bash
pip install openai-whisper cohere gtts sounddevice scipy torch
```

Install FFmpeg (macOS):

```bash
brew install ffmpeg
```

## API Key

Create a Cohere API key and replace:

```python
YOUR_API_KEY
```

with your own API key in `main.py`.

## How to Run

Run the project using:

```bash
python3 main.py
```

After running the program:

1. Wait until **"Speak now..."** appears.
2. Ask your question using the microphone.
3. The program converts your speech into text.
4. Cohere generates an AI response.
5. The response is converted into speech and played automatically.

## Demo Video

Watch the project demo here:

**Google Drive:**  
[PASTE_YOUR_VIDEO_LINK_HERE](https://drive.google.com/file/d/1FWJJ2epI4oon5aC3qbV3RtqWXP5901Xb/view?usp=sharing)

## Example

**User**

```
What is artificial intelligence?
```

**Assistant**

```
Artificial intelligence enables computers to perform tasks that normally require human intelligence.
```
