"use strict";
document.getElementById("research-form").addEventListener("submit", async event => {
  event.preventDefault();
  const button = document.getElementById("research-submit");
  const status = document.getElementById("research-status");
  const answer = document.getElementById("research-answer");
  button.disabled = true;
  status.textContent = "Researching saved data… This can take a few minutes.";
  answer.textContent = "";
  try {
    const response = await fetch("/api/search", {method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({question:document.getElementById("research-question").value})});
    if (!(response.headers.get("Content-Type") || "").includes("application/json"))
      throw new Error("Search unavailable or busy. Check the local server and try again.");
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Search failed");
    answer.textContent = result.answer;
    status.textContent = "Historical research complete. Evidence trace: " + result.trace;
  } catch (error) { status.textContent = error.message; }
  finally { button.disabled = false; }
});
