(function () {
  var stage = document.querySelector(".cx-stage");
  if (!stage) return;
  var steps = Array.prototype.slice.call(document.querySelectorAll(".cx-step"));
  var play = document.querySelector(".cx-play");
  var capN = stage.querySelector(".cx-cap-n");
  var capT = stage.querySelector(".cx-cap-t");
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var cur = 0, timer = null, playing = !reduce;
  function show(i) {
    cur = i;
    stage.setAttribute("data-step", i);
    steps.forEach(function (b, k) { b.classList.toggle("on", k === i); b.setAttribute("aria-current", k === i ? "step" : "false"); });
    capN.textContent = i + 1;
    capT.textContent = steps[i].querySelector("b").textContent;
  }
  function tick() { show((cur + 1) % steps.length); }
  function start() { stop(); if (playing) timer = setInterval(tick, 4200); }
  function stop() { if (timer) clearInterval(timer); timer = null; }
  function label() { play.textContent = playing ? "Pause" : "Play"; play.setAttribute("aria-pressed", playing ? "false" : "true"); }
  steps.forEach(function (b, k) { b.addEventListener("click", function () { show(k); start(); }); });
  play.addEventListener("click", function () { playing = !playing; label(); playing ? start() : stop(); });
  document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
  show(0); label(); start();
})();
