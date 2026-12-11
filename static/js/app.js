const codeBox = document.getElementById("code");
const result = document.getElementById("result");
let selectedLanguage = "Python";

document.querySelectorAll(".language").forEach(button => {
  button.addEventListener("click", () => {
    document.querySelectorAll(".language").forEach(item => item.classList.remove("selected"));
    button.classList.add("selected");
    selectedLanguage = button.dataset.lang;
    document.getElementById("language-label").textContent = selectedLanguage.toUpperCase();
    result.className = "result";
    result.textContent = selectedLanguage === "Python"
      ? "Python syntax checker is available."
      : "The " + selectedLanguage + " analyzer will be added in a later development step.";
  });
});

document.getElementById("check-btn").addEventListener("click", async () => {
  if (selectedLanguage !== "Python") {
    result.className = "result";
    result.textContent = "The first working syntax checker currently supports Python only.";
    return;
  }
  result.className = "result";
  result.textContent = "Checking Python syntax...";
  try {
    const response = await fetch("/api/check-python", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({code: codeBox.value})
    });
    const data = await response.json();
    result.className = data.ok ? "result good" : "result bad";
    result.textContent = data.ok
      ? "✓ " + data.message
      : "⚠ " + data.message + (data.line ? " (line " + data.line + ")" : "");
  } catch {
    result.className = "result bad";
    result.textContent = "Could not contact the backend. Is the Flask server running?";
  }
});

document.getElementById("clear-btn").addEventListener("click", () => {
  codeBox.value = "";
  result.className = "result";
  result.textContent = "Editor cleared.";
});

document.getElementById("ask-btn").addEventListener("click", async () => {
  const input = document.getElementById("question");
  const reply = document.getElementById("reply");
  if (!input.value.trim()) {
    reply.textContent = "Type a question first.";
    return;
  }
  reply.textContent = "Sending your question...";
  try {
    const response = await fetch("/api/assistant", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: input.value})
    });
    const data = await response.json();
    reply.textContent = data.reply;
  } catch {
    reply.textContent = "Could not contact the backend.";
  }
});
