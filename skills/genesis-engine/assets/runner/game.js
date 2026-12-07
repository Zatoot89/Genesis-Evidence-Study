"use strict";
const E = window.GenesisRunner;
const byId = id => document.getElementById(id);
const track = byId("track"), animal = byId("animal"), sprite = byId("sprite"), canvas = byId("model");
const message = byId("message"), startButton = byId("start");
let state = E.fresh(), previous = null, frame = 0, asset = null;
let lastPose = -1;
const rows = [100 / 6, 50, 500 / 6];
const rocks = E.obstacles.map(o => {
  const rock = document.createElement("div");
  rock.className = "rock";
  rock.setAttribute("aria-hidden", "true");
  rock.style.top = rows[o.lane] + "%";
  track.appendChild(rock);
  return rock;
});
function fallback() {
  asset = null;
  canvas.hidden = true;
  sprite.hidden = sprite.complete && sprite.naturalWidth === 0;
  byId("marker").hidden = !sprite.hidden;
}
sprite.addEventListener("error", () => {
  if (sprite.getAttribute("src") === "lion-sprite.webp") sprite.src = "lion-walk.gif";
  else fallback();
});
if (sprite.complete && !sprite.naturalWidth) fallback();
async function loadModel() {
  // The model companion is optional when distributing just the runner directory.
  for (const name of ["renderer.js", "models.js"]) {
    await new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = "../model/" + name;
      script.onload = resolve;
      script.onerror = reject;
      document.head.appendChild(script);
    });
  }
  const bytes = Uint8Array.from(atob(window.GENESIS_MODELS.lion), c => c.charCodeAt(0));
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  const hash = Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2, "0")).join("");
  if (hash !== "c79e8ebeecaef8c07c1e9c13af9ca23e31763821db804b31efbf2c7bee717b89") {
    const notice = byId("integrity");
    notice.textContent = "Lion model integrity check failed. Using the walking sprite.";
    notice.hidden = false;
    fallback();
    return;
  }
  asset = window.GenesisModel.parse(bytes.buffer);
  paint();
}
function paint() {
  animal.style.top = rows[state.lane] + "%";
  if (asset && lastPose !== Math.floor(state.time / 100)) {
    try {
      const ctx = canvas.getContext("2d");
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      window.GenesisModel.draw(ctx, asset, {x:130, y:140, scale:60, time:state.time / 1000, yaw:0, pitch:0.10, clip:"Walk"});
      canvas.hidden = false;
      sprite.hidden = true;
      byId("marker").hidden = true;
      lastPose = Math.floor(state.time / 100);
    } catch { fallback(); }
  }
  E.obstacles.forEach((o, i) => {
    const x = 19 + 85 * (o.hit - state.time) / E.travel;
    rocks[i].hidden = x < -5 || x > 105;
    rocks[i].style.left = x + "%";
  });
  byId("clock").textContent = ((E.duration - state.time) / 1000).toFixed(1) + " s";
  byId("score").textContent = state.cleared + (state.cleared === 1 ? " rock cleared" : " rocks cleared");
  const messages = {ready:"Ready to cross.", running:"Crossing the riverbed.", collision:"Hit a rock. Try another crossing.", finished:"Across the riverbed. Crossing complete!"};
  if (message.textContent !== messages[state.status]) message.textContent = messages[state.status];
  startButton.textContent = state.status === "ready" ? "Start crossing" : "Restart crossing";
  track.dataset.state = state.status;
  track.dataset.lane = String(state.lane);
}
function step(now) {
  if (previous !== null) E.advance(state, now - previous);
  previous = now;
  paint();
  if (state.status === "running") frame = requestAnimationFrame(step);
}
function start() {
  cancelAnimationFrame(frame);
  state = E.start();
  previous = performance.now();
  lastPose = -1;
  paint();
  frame = requestAnimationFrame(step);
}
function move(dir) {
  if (state.status !== "running") return;
  const now = performance.now();
  if (previous !== null) E.advance(state, now - previous);
  previous = now;
  E.move(state, dir);
  paint();
}
document.addEventListener("visibilitychange", () => { previous = document.hidden ? null : performance.now(); });
startButton.onclick = start;
byId("up").onclick = () => move(-1);
byId("down").onclick = () => move(1);
document.addEventListener("keydown", e => {
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  const key = e.key.toLowerCase();
  if (["arrowup","arrowleft","w","a","arrowdown","arrowright","s","d"].includes(key)) {
    e.preventDefault();
    if (!e.repeat) move(["arrowup","arrowleft","w","a"].includes(key) ? -1 : 1);
  } else if (key === "r" || (key === " " && e.target.tagName !== "BUTTON")) {
    e.preventDefault();
    if (!e.repeat && (key === "r" || state.status !== "running")) start();
  }
});
paint();
if (new URLSearchParams(location.search).get("render") !== "sprite") loadModel().catch(fallback);
