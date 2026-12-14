from fastapi import FastAPI, Query
from fastapi.responses import Response
import edge_tts

app = FastAPI()

@app.get("/")
def home():
    return {"status": "DukaanBook Madhur TTS Live"}

@app.get("/tts")
async def tts(
    text: str = Query(..., max_length=400),
    voice: str = Query("hi-IN-MadhurNeural")
):
    comm = edge_tts.Communicate(text.strip(), voice, rate="-4%", pitch="-2Hz")
    audio = bytearray()
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            audio.extend(chunk["data"])
    return Response(
        content=bytes(audio),
        media_type="audio/mpeg",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Cache-Control": "public, max-age=86400"
        }
    )
