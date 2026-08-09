const questionInput = document.getElementById("question");
const askButton = document.getElementById("ask-btn");
const chatContainer = document.getElementById("chat-container");


function addMessage(text, type) {
    const message = document.createElement("div");

    message.className = `message ${type}`;
    message.textContent = text;

    chatContainer.appendChild(message);

    chatContainer.scrollTop = chatContainer.scrollHeight;
}


async function askQuestion() {
    const question = questionInput.value.trim();

    if (!question) {
        return;
    }

    addMessage(question, "user");

    questionInput.value = "";
    askButton.disabled = true;
    askButton.textContent = "Thinking...";

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/query",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: question
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Request failed"
            );
        }

        addMessage(data.answer, "agent");

    } catch (error) {

        addMessage(
            "Error: " + error.message,
            "agent"
        );

    } finally {

        askButton.disabled = false;
        askButton.textContent = "Ask";
    }
}


askButton.addEventListener(
    "click",
    askQuestion
);


questionInput.addEventListener(
    "keydown",
    (event) => {

        if (event.key === "Enter") {
            askQuestion();
        }

    }
);