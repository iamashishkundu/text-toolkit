function showResult(bullets) {
  var result = document.getElementById("result");
  result.innerHTML = "";
  var ul = document.createElement("ul");
  bullets.forEach(function (b) {
    var li = document.createElement("li");
    li.textContent = b;
    ul.appendChild(li);
  });
  result.appendChild(ul);
}

function summarize() {
  var txt = document.getElementById("input").value;
  if (!txt.trim()) {
    return;
  }

  fetch("/summarize", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: txt }),
  })
    .then(function (res) {
      return res.json();
    })
    .then(function (data) {
      if (data.error) {
        document.getElementById("result").textContent = "Error: " + data.error;
        return;
      }
      showResult(data.bullets);
    })
    .catch(function (err) {
      document.getElementById("result").textContent = "Request failed";
    });
}

function addMsg(text, who) {
  var chat = document.getElementById("chat");
  var msg = document.createElement("div");
  msg.className = who === "user" ? "msg-user" : "msg-bot";
  msg.textContent = text;
  chat.appendChild(msg);
  chat.scrollTop = chat.scrollHeight;
}

function askQuestion() {
  var topic = document.getElementById("topic").value;
  var qInput = document.getElementById("question");
  var question = qInput.value;
  if (!question.trim()) {
    return;
  }

  addMsg(question, "user");
  qInput.value = "";

  fetch("/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ topic: topic, question: question }),
  })
    .then(function (res) {
      return res.json();
    })
    .then(function (data) {
      if (data.error) {
        addMsg("Error: " + data.error, "bot");
        return;
      }
      addMsg(data.answer, "bot");
    })
    .catch(function (err) {
      addMsg("Request failed", "bot");
    });
}

function showTags(tags) {
  var result = document.getElementById("tagResult");
  result.innerHTML = "";
  tags.forEach(function (t) {
    var span = document.createElement("span");
    span.className = "tag";
    span.textContent = t;
    result.appendChild(span);
  });
}

function getTags() {
  var txt = document.getElementById("tagInput").value;
  if (!txt.trim()) {
    return;
  }

  fetch("/tags", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: txt }),
  })
    .then(function (res) {
      return res.json();
    })
    .then(function (data) {
      if (data.error) {
        document.getElementById("tagResult").textContent = "Error: " + data.error;
        return;
      }
      showTags(data.tags);
    })
    .catch(function (err) {
      document.getElementById("tagResult").textContent = "Request failed";
    });
}

document.getElementById("btn").addEventListener("click", summarize);
document.getElementById("askBtn").addEventListener("click", askQuestion);
document.getElementById("tagBtn").addEventListener("click", getTags);
