from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import asyncio
from pathlib import Path
import sys
from fastapi import WebSocket


# Import your assistant core
sys.path.append(str(Path(__file__).parent.parent))
from core.assistant import chat_with_model

app = FastAPI()
from pathlib import Path
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

async def generate_stream(prompt: str):
    """Generator that yields assistant responses chunk by chunk"""
    # Simulate streaming (replace with your actual streaming logic)
    full_response = chat_with_model(prompt)
    for chunk in full_response.split():
        yield f"data: {chunk}\n\n"
        await asyncio.sleep(0.05)  # Simulate processing delay

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/chat")
async def chat_endpoint(prompt: str):
    return StreamingResponse(
        generate_stream(prompt),
        media_type="text/event-stream"
    )

@app.websocket("/collab")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        # Broadcast to other collaborators
        await websocket.send_text(f"User edited: {data}")