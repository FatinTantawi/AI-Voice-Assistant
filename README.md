# AI Voice Assistant

## Description

This project is an AI Voice Assistant built with Python. It allows the user to ask a question using the microphone, converts the speech into text using OpenAI Whisper, generates an AI response using Cohere, and converts the response into speech using gTTS.

The project can be used through the terminal or through a graphical user interface.

## Features

- Record voice using the microphone
- Convert speech to text using OpenAI Whisper
- Generate AI responses using Cohere
- Convert text to speech using gTTS
- Play the AI response automatically
- Graphical user interface for easy interaction
- Terminal-based version available

## Technologies Used

- Python
- OpenAI Whisper
- Cohere API
- gTTS
- SoundDevice
- SciPy
- Torch
- FFmpeg
- Tkinter

## Project Structure

```text
ai-voice-assistant/
│── main.py
│── gui.py
│── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install openai-whisper cohere gtts sounddevice scipy torch
```

Install FFmpeg on macOS:

```bash
brew install ffmpeg
```

## API Key

Create a Cohere API key and replace:

```python
YOUR_API_KEY
```

with your own API key in the Python files.

## How to Run

To run the graphical interface:

```bash
python3 gui.py
```

Or run the terminal version:

```bash
python3 main.py
```

## How It Works

1. Start the program.
2. Click **Start Recording** when using the graphical interface.
3. Ask a question using the microphone.
4. Whisper converts the voice into text.
5. Cohere generates an AI response.
6. gTTS converts the response into speech.
7. The assistant plays the answer automatically.

## Demo Video

Watch the project demonstration here:

**Google Drive:**  
https://drive.google.com/file/d/1FWJJ2epI4oon5aC3qbV3RtqWXP5901Xb/view?usp=sharing
https://drive.google.com/file/d/1Dc8SKECT5O7utSEXE2giz_x943_0jyUx/view?usp=sharing

## Example

**User:**

```text
What is artificial intelligence?
```

**Assistant:**

```text
Artificial intelligence enables computers to perform tasks that normally require human intelligence.
```
