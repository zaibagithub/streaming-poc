from fastapi import FastAPI, WebSocket
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import time, asyncio

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# POLLING
# -------------------------
@app.get("/poll")
def polling():
    return {"message": "This is my first example"}

# -------------------------
# SSE
# -------------------------
def sse_generator():
    words = "This is my first example".split()
    while True:
        for word in words:
            yield f"data: {word}\n\n"
            time.sleep(1)

@app.get("/sse")
def sse():
    return StreamingResponse(
        sse_generator(),
        media_type="text/event-stream"
    )

# -------------------------
# WEBSOCKET
# -------------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    words = "This is my first example".split()

    while True:
        for word in words:
            await websocket.send_text(word)
            await asyncio.sleep(1)

# -------------------------
# STATIC FILES 
# -------------------------
app.mount("/static", StaticFiles(directory="static"), name="static")
