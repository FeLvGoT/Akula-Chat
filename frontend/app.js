 // Iegūst HTML elementus no lapas
const messageForm = document.getElementById("messageForm");
const nicknameInput = document.getElementById("nicknameInput");
const messageInput = document.getElementById("messageInput");
const messages = document.getElementById("messages");

// Izveido savienojumu ar serveri
const socket = io();

// Pārbauda, vai savienojums ar serveri ir izveidots
socket.on("connect", () => {
    console.log("Socket.IO savienojums ir izveidots");
});

// Saņem jaunu ziņojumu no servera
socket.on("new_message", (message) => {
    displayMessage(message);
    messages.scrollTop = messages.scrollHeight;
});

// Ielādē saglabāto lietotāja niku
nicknameInput.value = localStorage.getItem("nickname") || "";

// Izveido un parāda vienu ziņojumu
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

// Ielādē ziņojumu vēsturi no datubāzes
async function loadMessages() {
    try {
        const response = await fetch("/api/messages");

        if (!response.ok) {
            throw new Error("Neizdevās ielādēt ziņas");
        }

        const data = await response.json();

        // Notīra esošos ziņojumus
        messages.innerHTML = "";

        // Parāda visus saņemtos ziņojumus
        data.forEach(displayMessage);

        // noskrolo uz pēdējo ziņojumu
        messages.scrollTop = messages.scrollHeight;

    } catch (error) {
        console.error("Kļūda:", error);
    }
}

// Apstrādā ziņojuma nosūtīšanu
messageForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    // Iegūst ievadīto niku un ziņojumu
    const nickname = nicknameInput.value.trim();
    const text = messageInput.value.trim();

    // Pārbauda, vai abi lauki ir aizpildīti
    if (!nickname || !text) {
        return;
    }

    // Pārbauda ievadītā teksta garumu
    if (nickname.length > 20 || text.length > 1000) {
        alert("Niks vai ziņas teksts ir par garu!");
        return;
    }

    try {
        // Nosūta ziņojumu serverim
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
            throw new Error(result.error || "Neizdevās nosūtīt ziņu");
        }

        // Saglabā niku pārlūkprogrammā
        localStorage.setItem("nickname", nickname);

        // Notīra ziņojuma ievades lauku
        messageInput.value = "";

        // Skrolo uz pēdējo ziņojumu
        messages.scrollTop = messages.scrollHeight;

    } catch (error) {
        console.error("Kļūda:", error);
        alert(error.message);
    }
});

// Ielādē ziņojumus, atverot lapu
loadMessages();
