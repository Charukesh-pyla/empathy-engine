from fastapi import FastAPI
from app.emotion_model import detect_emotion
from app.voice_mapper import map_voice_style
from app.tts_engine import generate_speech
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
import os
app = FastAPI()
output_dir = os.path.join(os.getcwd(), "output")
app.mount("/output", StaticFiles(directory=output_dir), name="output")

# @app.get("/")
# def home():
#     return {"message": "Empathy Engine Running"}

@app.post("/generate")
def generate(text: str):

    emotion, score = detect_emotion(text)

    style = map_voice_style(emotion)

    audio = generate_speech(text, score)
    return {
        "text": text,
        "emotion": emotion,
        "confidence": score,
        "voice_style": style,
        "audio_file": "/" + audio
    }
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def demo(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})