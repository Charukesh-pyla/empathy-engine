import requests
import os
from dotenv import load_dotenv
import time
import uuid



load_dotenv()

API_KEY = os.getenv("ELEVENLABS_API_KEY")

VOICE_ID = "EXAVITQu4vr4xnSDxMaL"

def generate_speech(text, emotion_strength):

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    stability = max(0.3, 1 - emotion_strength)

    data = {
        "text": text,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": 0.75
        }
    }

    response = requests.post(url, json=data, headers=headers)

    # ensure output folder exists
    os.makedirs("output", exist_ok=True)

    filename = f"speech_{int(time.time())}.mp3"
    file_path = f"output/{filename}"

    if response.status_code == 200:
        with open(file_path, "wb") as f:
            f.write(response.content)
        print("Audio saved successfully")
    else:
        print("ElevenLabs error:", response.text)

    return file_path