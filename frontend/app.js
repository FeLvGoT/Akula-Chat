
const messageForm = document.getElementById("messageForm");
const nicknameInput = document.getElementById("nicknameInput");
const messageInput = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const socket = io();

socket.on("connect", () => {
    console.log("Socket.IO подключен!");
});

socket.on("new_message", (message) => {
    displayMessage(message);
    messages.scrollTop = messages.scrollHeight;
});

// Saglaba lietotaja niku browsera
nicknameInput.value = localStorage.getItem("nickname") || "";

// Izveido HTML elementu vienai zinai
function displayMessage(message) {
    const messageElement = document.createElement("div");
    messageElement.className = "message";

    const author = document.createElement("div");
    author.className = "message-author";
    author.textContent = message.nickname;

    const text = document.createElement("div");
    text.className = "message-text";
    text.textContent = message.message;

    messageElement.appendChild(author);
    messageElement.appendChild(text);

    messages.appendChild(messageElement);
}

// Ielade zinu vesturi no datubazes
async function loadMessages() {
    try {
        const response = await fetch("/api/messages");

        if (!response.ok) {
            throw new Error("Neizdevas ieladet zinas");
        }

        const data = await response.json();

        messages.innerHTML = "";

        data.forEach(displayMessage);

        messages.scrollTop = messages.scrollHeight;

    } catch (error) {
        console.error("Kluda:", error);
    }
}

// Nosuta jaunu zinu uz serveri
messageForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const nickname = nicknameInput.value.trim();
    const text = messageInput.value.trim();

    if (!nickname || !text) {
        return;
    }

    if (nickname.length > 20 || text.length > 1000) {
        alert("Niks vai zinas teksts ir par garu!");
        return;
    }

    try {
        const response = await fetch("/api/messages", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                nickname: nickname,
                message: text
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Neizdevas nosutit zinu");
        }

        // Saglaba niku browsera
        localStorage.setItem("nickname", nickname);

        messageInput.value = "";
        messages.scrollTop = messages.scrollHeight;

    } catch (error) {
        console.error("Kluda:", error);
        alert(error.message);
    }
});

// Ielade zinas, atverot lapu
loadMessages();
