#!/usr/bin/env python3
"""WebSocket server that broadcasts messages to connected clients."""

import asyncio
import websockets
from websockets.exceptions import ConnectionClosed


connected_clients = set()


async def connection_handler(websocket):
    """Handle messages and broadcast them to connected clients."""
    connected_clients.add(websocket)

    try:
        async for message in websocket:
            for client in connected_clients.copy():
                try:
                    await client.send(f"B:{message}")
                except ConnectionClosed:
                    connected_clients.discard(client)
    finally:
        connected_clients.discard(websocket)


async def main():
    """Start the WebSocket broadcast server."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
