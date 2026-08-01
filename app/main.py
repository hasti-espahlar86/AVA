import asyncio
from io import BytesIO
from pathlib import Path

import edge_tts
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response, FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="AVA")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

BASE_DIR = Path(__file__).resolve().parent
INDEX_HTML = BASE_DIR / "templates" / "index.html"
VOICE_NAME = "fa-IR-DilaraNeural"


@app.get("/", response_class=HTMLResponse)
async def home():
    return FileResponse(INDEX_HTML, media_type="text/html")


async def text_to_speech(text: str, voice: str = VOICE_NAME) -> bytes:
    communicate = edge_tts.Communicate(text, voice)
    buffer = BytesIO()

    async for message in communicate.stream():
        if message["type"] == "audio":
            buffer.write(message["data"])

    return buffer.getvalue()


@app.post("/api/tts")
async def tts_api(payload: dict):
    text = payload.get("text", "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="لطفا متن را وارد کنید.")

    try:
        audio_bytes = await text_to_speech(text)
        return Response(content=audio_bytes, media_type="audio/mpeg")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"خطا در تبدیل به صوت: {exc}")
