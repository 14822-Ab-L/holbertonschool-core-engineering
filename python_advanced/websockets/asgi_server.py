#!/usr/bin/env python3
"""Starlette ASGI application with a browser-based WebSocket client."""

from pathlib import Path

from starlette.applications import Starlette
from starlette.responses import FileResponse
from starlette.routing import Route, WebSocketRoute, Mount
from starlette.staticfiles import StaticFiles
from starlette.websockets import WebSocketDisconnect


BASE_DIR = Path(__file__).resolve().parent


async def homepage(request):
    """Serve the browser client homepage."""
    return FileResponse(BASE_DIR / "index.html")


async def websocket_endpoint(websocket):
    """Accept connections and echo messages back to the sender."""
    await websocket.accept()

    try:
        while True:
            message = await websocket.receive_text()
            await websocket.send_text(message)
    except WebSocketDisconnect:
        pass


app = Starlette(routes=[
    Route("/", homepage),
    WebSocketRoute("/ws", websocket_endpoint),
    Mount(
        "/static",
        app=StaticFiles(directory=BASE_DIR),
        name="static"
    ),
])
