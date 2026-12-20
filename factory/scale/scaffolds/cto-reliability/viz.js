const FAILURES = ["ECONNRESET", "HTTP 503 Service Unavailable"];

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

function addLog(text, kind) {
  const li = document.createElement("li");
  if (kind) li.className = kind;
  li.textContent = text;
  document.getElementById("log").append(li);
}

function setProgress(pct, show) {
  const wrap = document.getElementById("progress");
  const bar = document.getElementById("progress-bar");
  wrap.hidden = !show;
  bar.style.width = pct + "%";
}

async function loadModel() {
  const btn = document.getElementById("go");
  const status = document.getElementById("status");
  const scene = document.getElementById("scene");
  const model = document.getElementById("model");
  btn.disabled = true;
  document.getElementById("log").replaceChildren();
  model.hidden = true;
  scene.classList.add("empty");
  status.textContent = "téléchargement…";
  setProgress(8, true);

  const attemptLimit = 3;
  for (let n = 1; n <= attemptLimit; n++) {
    setProgress(n * 28, true);
    if (n < attemptLimit) {
      const reason = FAILURES[(n - 1) % FAILURES.length];
      addLog("✕ cdn/" + reason + " (essai " + n + ")", "fail");
      status.textContent = "échec · nouvel essai";
      await sleep(480);
      continue;
    }
    addLog("✓ 200 OK · lampe.glb · " + n + " essais", "ok");
    setProgress(100, true);
    await sleep(220);
    model.hidden = false;
    scene.classList.remove("empty");
    status.textContent = "lampe.glb prêt";
    setProgress(100, false);
  }
  btn.disabled = false;
}

document.getElementById("go").addEventListener("click", () => {
  loadModel();
});
