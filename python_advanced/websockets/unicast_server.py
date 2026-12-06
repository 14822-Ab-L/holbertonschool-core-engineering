#!/usr/bin/env python3
"""WebSocket server that sends unicast responses to clients."""

import asyncio
import websockets


connected_clients = set()


async def connection_handler(websocket):
    """Handle messages from an individual connected client."""
    connected_clients.add(websocket)

    try:
        async for message in websocket:
            await websocket.send(f"U:{message}")
    finally:
        connected_clients.remove(websocket)


async def main():
    """Start the WebSocket unicast server."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
