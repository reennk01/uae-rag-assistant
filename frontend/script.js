
const API_URL = "http://127.0.0.1:8000/ask";

const chatForm = document.getElementById("chat-form");
const questionInput = document.getElementById("question");
const messages = document.getElementById("messages");
const welcome = document.querySelector(".welcome");
const sendButton = document.getElementById("send-button");
const newChatButton = document.getElementById("new-chat");

// Add a message to the chat
function addMessage(text, type) {
    const message = document.createElement("div");
    message.className = `message ${type}`;
    message.textContent = text;

    messages.appendChild(message);
    return message;
}

// Handle suggested questions
function useSuggestion(question) {
    questionInput.value = question;
    chatForm.requestSubmit();
}

// Safely format basic Markdown in AI answers
function formatAnswer(text) {
    const safeText = text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");

    return safeText
        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
        .replace(/\n/g, "<br>");
}

// Automatically resize the text box
questionInput.addEventListener("input", function() {
    questionInput.style.height = "auto";
    questionInput.style.height =
        Math.min(questionInput.scrollHeight, 130) + "px";
});

// Enter sends, Shift + Enter creates a new line
questionInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();

        if (event.isComposing || event.keyCode === 229) {
            return;
        }

        chatForm.requestSubmit();
    }
});

// Send question to FastAPI
chatForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const question = questionInput.value.trim();

    if (!question || sendButton.disabled) return;

    welcome.style.display = "none";

    addMessage(question, "user-message");

    questionInput.value = "";
    questionInput.style.height = "auto";

    sendButton.disabled = true;
    sendButton.textContent = "...";

    const loadingMessage = addMessage("", "ai-message loading");

    loadingMessage.innerHTML = `
        Thinking
        <span></span>
        <span></span>
        <span></span>
    `;

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        loadingMessage.classList.remove("loading");
        loadingMessage.innerHTML = formatAnswer(data.answer);

        // Display retrieved sources without BM25 scores
        if (data.sources && data.sources.length > 0) {
            const sourceHeading = document.createElement("p");
            sourceHeading.className = "source-heading";
            sourceHeading.textContent = "📚 Retrieved sources";

            loadingMessage.appendChild(sourceHeading);

            data.sources.forEach((source, index) => {
                const sourceItem = document.createElement("div");
                sourceItem.className = "source-card";
                sourceItem.textContent =
                    `${index + 1}. ${source.question}`;

                loadingMessage.appendChild(sourceItem);
            });
        }

    } catch (error) {
        loadingMessage.classList.remove("loading");

        loadingMessage.textContent =
            "Sorry, I couldn't connect to the assistant. " +
            "Please make sure the backend is running and try again.";

        console.error("API error:", error);

    } finally {
        sendButton.disabled = false;
        sendButton.textContent = "↑";
        questionInput.focus();

        const chatArea = document.querySelector(".chat-area");
        chatArea.scrollTop = chatArea.scrollHeight;
    }
});

// Start a fresh conversation
newChatButton.addEventListener("click", function() {
    messages.innerHTML = "";
    welcome.style.display = "block";
    questionInput.value = "";
    questionInput.style.height = "auto";
    questionInput.focus();
});
