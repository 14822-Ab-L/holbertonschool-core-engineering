# Real-Time Communication with WebSockets

This directory contains Python exercises focused on real-time communication between clients and servers using WebSockets and asynchronous programming.

## Topics

- WebSocket communication
- HTTP request-response vs. persistent connections
- WebSocket servers and clients
- Asynchronous programming with `async` and `await`
- Handling multiple client connections
- Sending and receiving messages
- Message validation
- Unicast communication
- Broadcast communication
- Connection management
- ASGI (Asynchronous Server Gateway Interface)
- Starlette framework
- Uvicorn ASGI server
- Browser-based WebSocket clients
- HTML, CSS and JavaScript integration

## Activities

| **File** | **Description** |
|---|---|
| `echo_server.py` | Creates a WebSocket server that echoes messages back to the connected client. |
| `ws_client.py` | Implements a WebSocket client that connects to a server, sends a message, and receives a response. |
| `validation_server.py` | Adds basic message validation to reject empty messages and respond to valid messages. |
| `unicast_server.py` | Implements unicast communication by sending messages only to the client that initiated them. |
| `broadcast_server.py` | Implements broadcast communication by distributing messages to all connected clients. |
| `asgi_server.py` | Integrates WebSocket communication into an ASGI application using Starlette and Uvicorn. |
| `index.html` | Provides the HTML structure for the browser-based WebSocket client. |
| `chat.js` | Handles WebSocket connections and real-time message exchange in the browser. |
| `style.css` | Provides styling for the browser-based WebSocket client. |
