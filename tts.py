import subprocess
import base64
import os
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/tts")
async def tts(text: str):
    mp3_file = "out.mp3"
    raw_file = "out.raw"

    # Generate speech using edge-tts
    cmd = [
        "edge-tts",
        "--voice", "en-US-GuyNeural",
        "--text", text,
        "--write-media", mp3_file
    ]
    subprocess.run(cmd, check=True)

    # Convert MP3 to raw PCM (8kHz, 8-bit unsigned, mono)
    ffmpeg_cmd = [
        "ffmpeg", "-y", "-i", mp3_file,
        "-f", "u8", "-ac", "1", "-ar", "8000", raw_file
    ]
    subprocess.run(ffmpeg_cmd, check=True)

    with open(raw_file, "rb") as f:
        raw = f.read()

    audio_b64 = base64.b64encode(raw).decode()

    return JSONResponse({
        "rate": 8000,
        "format": "pcm_u8",
        "length": len(raw),
        "audio": audio_b64
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)
