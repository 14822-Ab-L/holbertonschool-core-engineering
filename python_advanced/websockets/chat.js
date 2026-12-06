const socket = new WebSocket("ws://localhost:8000/ws");

const form = document.querySelector("#message-form");
const input = document.querySelector("#message-input");
const messages = document.querySelector("#messages");
const status = document.querySelector("#connection-status");

function displayMessage(message, type) {
    const placeholder = messages.querySelector(".placeholder");

    if (placeholder) {
        placeholder.remove();
    }

    const messageElement = document.createElement("p");
    messageElement.classList.add("message", type);
    messageElement.textContent = message;

    messages.appendChild(messageElement);
    messages.scrollTop = messages.scrollHeight;
}

socket.onopen = function () {
    status.textContent = "Connected";
    status.classList.add("connected");
};

socket.onmessage = function (event) {
    displayMessage(event.data, "received");
};

socket.onclose = function () {
    status.textContent = "Disconnected";
    status.classList.remove("connected");
};

socket.onerror = function () {
    status.textContent = "Connection error";
    status.classList.remove("connected");
};

form.addEventListener("submit", function (event) {
    event.preventDefault();

    const message = input.value;

    if (socket.readyState === WebSocket.OPEN && message.trim() !== "") {
        socket.send(message);
        displayMessage(message, "sent");
        input.value = "";
    }
});
