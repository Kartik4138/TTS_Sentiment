import os
import uuid
import asyncio

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from services.emotion import detect_emotion
from services.intensity import calculate_linguistic_intensity, compute_final_intensity
from services.voice_mapper import map_emotion_to_settings
from services.tts import generate_audio_chunk

app = FastAPI(title="Empathy Engine")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

os.makedirs("static/audio", exist_ok=True)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/generate", response_class=HTMLResponse)
async def generate(request: Request, text: str = Form(...)):

    # Detect emotion for full text
    emotion, confidence = await asyncio.to_thread(
        detect_emotion, text
    )

    linguistic_score = calculate_linguistic_intensity(text)
    intensity = compute_final_intensity(confidence, linguistic_score)

    settings = map_emotion_to_settings(emotion, intensity)

    final_filename = f"static/audio/{uuid.uuid4()}.mp3"

    await asyncio.to_thread(
        generate_audio_chunk,
        text,
        settings,
        final_filename
    )

    return templates.TemplateResponse("index.html", {
        "request": request,
        "audio_file": final_filename,
        "emotion": emotion,
        "intensity": round(intensity, 2),
        "text": text
    })
