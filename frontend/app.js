document.getElementById("classifyBtn").addEventListener("click", async () => {
  const text = document.getElementById("text").value;
  const resBox = document.getElementById("result");
  resBox.textContent = "Calling backend...";
  try {
    const resp = await fetch("http://127.0.0.1:5000/classify", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({text})
    });
    const json = await resp.json();
    resBox.textContent = JSON.stringify(json, null, 2);
  } catch (e) {
    resBox.textContent = "Error: " + e;
  }
});
