boDOCTYPE html>
<html>
<head>
  <title>Study & Homework Planner</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="card">
    <h1>Study Focus Timer</h1>
    <p id="timer">25:00</p>
    <button onclick="startTimer()">Start</button>
    <button onclick="resetTimer()">Reset</button>

    <hr>

    <h2>Subjects & Homework</h2>
    <p id="progressText">0% Completed (0/0)</p>
    <div class="progress-container">
      <div id="progressBar"></div>
    </div>

    <div class="input-row">
      <input type="text" id="taskInput" placeholder="e.g. Math - Algebra worksheet">
      <button onclick="addTask()">Add</button>
    </div>
    <ul id="taskList"></ul>
  </div>
  <script src="script.js"></script>
</body>
</html>
dy {
  font-family: Arial, sans-serif;
  background-color: #f0f4f8;
  display: flex;
  justify-content: center;
  padding: 40px 15px;
  margin: 0;
}

.card {
  background: white;
  padding: 30px;
  border-radius: 12px;
  text-align: center;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
}

#timer {
  font-size: 48px;
  font-weight: bold;
  margin: 15px 0;
  color: #2563eb;
}

button {
  padding: 10px 16px;
  font-size: 15px;
  margin: 4px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  background-color: #2563eb;
  color: white;
}

hr {
  margin: 25px 0;
  border: none;
  border-top: 1px solid #e2e8f0;
}

#progressText {
  font-size: 14px;
  font-weight: bold;
  color: #475569;
  margin-bottom: 6px;
}

.progress-container {
  width: 100%;
  height: 12px;
  background-color: #e2e8f0;
  border-radius: 999px;
  overflow: hidden;
  margin-bottom: 18px;
}

#progressBar {
  width: 0%;
  height: 100%;
  background-color: #16a34a;
  transition: width 0.3s ease;
}

.input-row {
  display: flex;
  gap: 6px;
  margin-bottom: 15px;
}

input {
  flex: 1;
  padding: 10px;
  font-size: 15px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
}

ul {
  list-style: none;
  padding: 0;
  text-align: left;
}

li {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f8fafc;
  padding: 10px 12px;
  margin-bottom: 8px;
  border-radius: 6px;
  cursor: pointer;
}

li.done span {
  text-decoration: line-through;
  color: #94a3b8;
}

.delete-btn {
  background-color: #ef4444;
  padding: 5px 10px;
  font-size: 13px;
}let timeLeft = 25 * 60;
let timerInterval = null;

function updateDisplay() {
  let minutes = Math.floor(timeLeft / 60);
  let seconds = timeLeft % 60;
  document.getElementById("timer").textContent =
    `${minutes}:${seconds < 10 ? "0" : ""}${seconds}`;
}

function startTimer() {
  if (timerInterval) return;
  timerInterval = setInterval(() => {
    if (timeLeft > 0) {
      timeLeft--;
      updateDisplay();
    } else {
      clearInterval(timerInterval);
      alert("Time is up! Take a 5-minute break.");
    }
  }, 1000);
}

function resetTimer() {
  clearInterval(timerInterval);
  timerInterval = null;
  timeLeft = 25 * 60;
  updateDisplay();
}

function updateProgress() {
  let total = document.querySelectorAll("#taskList li").length;
  let completed = document.querySelectorAll("#taskList li.done").length;
  let percent = total === 0 ? 0 : Math.round((completed / total) * 100);

  document.getElementById("progressBar").style.width = percent + "%";
  document.getElementById("progressText").textContent =
    `${percent}% Completed (${completed}/${total})`;
}

function saveTasks() {
  let tasks = [];
  document.querySelectorAll("#taskList li").forEach((li) => {
    tasks.push({
      text: li.querySelector("span").textContent,
      done: li.classList.contains("done")
    });
  });
  localStorage.setItem("studyTasks", JSON.stringify(tasks));
  updateProgress();
}

function createTaskElement(taskText, isDone = false) {
  let li = document.createElement("li");
  if (isDone) li.classList.add("done");

  let span = document.createElement("span");
  span.textContent = taskText;
  li.onclick = () => {
    li.classList.toggle("done");
    saveTasks();
  };

  let delBtn = document.createElement("button");
  delBtn.textContent = "X";
  delBtn.className = "delete-btn";
  delBtn.onclick = (e) => {
    e.stopPropagation();
    li.remove();
    saveTasks();
  };

  li.appendChild(span);
  li.appendChild(delBtn);
  document.getElementById("taskList").appendChild(li);
}

function addTask() {
  let input = document.getElementById("taskInput");
  let taskText = input.value.trim();
  if (taskText === "") return;

  createTaskElement(taskText);
  saveTasks();
  input.value = "";
}

function loadTasks() {
  let saved = JSON.parse(localStorage.getItem("studyTasks")) || [];
  saved.forEach((task) => createTaskElement(task.text, task.done));
  updateProgress();
}

loadTasks();
