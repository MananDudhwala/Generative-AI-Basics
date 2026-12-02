let tasks = [];
document.getElementById("addButton").addEventListener("click", function () {
    console.log("Add Task button clicked");
    const input = document.getElementById("taskInput").value;
    if (input) {
        tasks.push(input);
        renderTasks();
        document.getElementById("taskInput").value = '';
    }
});

function renderTasks() {
    const taskList = document.getElementById("taskList");
    taskList.innerHTML = '';
    tasks.forEach((task, index) => {
        const li = document.createElement("li");
        li.textContent = task;
        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.onclick = function () {
            tasks.splice(index, 1);
            renderTasks();
        };
        li.appendChild(deleteButton);
        taskList.appendChild(li);
    });
}
const themeToggle = document.getElementById("themeToggle");
let isDarkMode = false;

themeToggle.addEventListener("click", function() {
    isDarkMode = !isDarkMode;
    document.body.classList.toggle("dark-mode", isDarkMode);
    localStorage.setItem("darkMode", isDarkMode);
});
window.addEventListener("load", () => {
    isDarkMode = JSON.parse(localStorage.getItem("darkMode"));
    document.body.classList.toggle("dark-mode", isDarkMode);
});
