const chatToggle = document.getElementById("chat-toggle");
const chatContainer = document.getElementById("chat-container");
const chatWindow = document.getElementById("chat-window");
const userInput = document.getElementById("user-input");
const faqSelect = document.getElementById("faq-select");

// Show/hide chatbot UI
chatToggle.addEventListener("click", () => {
  chatContainer.classList.toggle("show");
});

// Send message on Enter
userInput.addEventListener("keydown", function (e) {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

function sendMessage() {
  const message = userInput.value.trim();
  if (!message) return;

  appendMessage("You", message);
  userInput.value = "";

  // Show typing bubble
  const typingBubble = document.createElement("div");
  typingBubble.classList.add("bubble", "bot");
  typingBubble.textContent = "Typing...";
  chatWindow.appendChild(typingBubble);
  chatWindow.scrollTop = chatWindow.scrollHeight;

  fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  })
    .then((res) => res.json())
    .then((data) => {
      chatWindow.removeChild(typingBubble);
      appendMessage("Bot", data.response);
    })
    .catch(() => {
      chatWindow.removeChild(typingBubble);
      appendMessage("Bot", "Something went wrong.");
    });
}

function appendMessage(sender, text) {
  const msg = document.createElement("div");
  msg.classList.add("bubble");

  if (sender.toLowerCase() === "you") {
    msg.classList.add("user");
  } else {
    msg.classList.add("bot");
  }

  const time = new Date().toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });

  const timestamp = document.createElement("div");
  timestamp.classList.add("chat-time");
  timestamp.textContent = time;

  msg.textContent = text;
  msg.appendChild(timestamp);

  chatWindow.appendChild(msg);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

// Load FAQs into dropdown
fetch("/static/faq_data.json")
  .then((res) => res.json())
  .then((data) => {
    Object.keys(data).forEach((question) => {
      const option = document.createElement("option");
      option.value = question;
      option.textContent = question;
      faqSelect.appendChild(option);
    });
  });

faqSelect.addEventListener("change", () => {
  if (faqSelect.value) {
    userInput.value = faqSelect.value;
  }
});
