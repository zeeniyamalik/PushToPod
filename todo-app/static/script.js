const todoForm = document.querySelector("#todo-form");
const todoTitle = document.querySelector("#todo-title");
const todoList = document.querySelector("#todo-list");
const appVersion = document.querySelector("#app-version");
const message = document.querySelector("#message");

async function loadVersion() {
  try {
    const response = await fetch("/version");
    if (!response.ok) throw new Error("Could not load version");
    const data = await response.json();
    appVersion.textContent = data.version;
  } catch (error) {
    appVersion.textContent = "unavailable";
  }
}

async function loadTodos() {
  try {
    const response = await fetch("/todos");
    if (!response.ok) throw new Error("Could not load to dos");
    const todos = await response.json();

    todoList.replaceChildren();
    todos.forEach((todo) => {
      const item = document.createElement("li");
      item.textContent = todo.title;
      todoList.appendChild(item);
    });
  } catch (error) {
    message.textContent = error.message;
  }
}

todoForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  message.textContent = "";

  const title = todoTitle.value.trim();
  if (!title) {
    message.textContent = "Please enter a to do.";
    return;
  }

  try {
    const response = await fetch("/todos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });

    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "Could not add to do");
    }

    todoTitle.value = "";
    await loadTodos();
  } catch (error) {
    message.textContent = error.message;
  }
});

loadVersion();
loadTodos();
