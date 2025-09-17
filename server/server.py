import os
import time
import asyncio
from dataclasses import dataclass, field
from typing import Dict, Optional

from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.responses import StreamingResponse, Response

TOKEN = os.getenv("INGEST_TOKEN", "supersecreto")
app = FastAPI(title="Video Ingest Server", version="1.0.0")

@dataclass
class StreamState:
    frame: Optional[bytes] = None
    event: asyncio.Event = field(default_factory=asyncio.Event)
    last_update: float = 0.0

streams: Dict[str, StreamState] = {}

def get_stream(device_id: str) -> StreamState:
    if device_id not in streams:
        streams[device_id] = StreamState()
    return streams[device_id]

@app.post("/ingest/{device_id}")
async def ingest_frame(
    device_id: str,
    frame: UploadFile = File(...),
    token: str = Query("", description="Token de autenticación simple"),
):
    if token != TOKEN:
        raise HTTPException(status_code=401, detail="Token inválido")

    content = await frame.read()
    if not content:
        raise HTTPException(status_code=400, detail="Frame vacío")

    st = get_stream(device_id)
    st.frame = content
    st.last_update = time.time()
    st.event.set()
    st.event = asyncio.Event()
    return {"ok": True, "device_id": device_id, "bytes": len(content)}

@app.get("/latest/{device_id}.jpg")
async def latest_jpg(device_id: str):
    st = get_stream(device_id)
    if not st.frame:
        raise HTTPException(status_code=404, detail="Aún no hay frame")
    return Response(st.frame, media_type="image/jpeg")

@app.get("/video/{device_id}")
async def video_stream(device_id: str, fps: float = 15.0):
    boundary = "frame"
    st = get_stream(device_id)

    async def gen():
        while True:
            if not st.frame:
                await asyncio.sleep(0.05)
                continue
            try:
                await asyncio.wait_for(st.event.wait(), timeout=max(1.0 / max(fps, 0.1), 0.01))
            except asyncio.TimeoutError:
                pass
            chunk = (
                f"--{boundary}\r\n"
                f"Content-Type: image/jpeg\r\n"
                f"Content-Length: {len(st.frame)}\r\n\r\n"
            ).encode() + st.frame + b"\r\n"
            yield chunk

    return StreamingResponse(
        gen(),
        media_type=f"multipart/x-mixed-replace; boundary={boundary}",
    )

@app.get("/")
def root():
    return {"status": "ok", "devices": list(streams.keys()), "docs": "/docs"}
