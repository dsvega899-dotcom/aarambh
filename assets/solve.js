/* Prep Library: "Watch the solution" — a step-by-step explainer that reveals and reads each step aloud
   (browser's own speech voice; nothing is sent anywhere). */
(function () {
  "use strict";
  var boxes = document.querySelectorAll("[data-solve]");
  if (!boxes.length) return;
  var synth = window.speechSynthesis || null, voice = null;
  function pickVoice() {
    if (!synth) return;
    var vs = synth.getVoices();
    voice = vs.filter(function (v) { return /en-IN/i.test(v.lang); })[0] || vs.filter(function (v) { return /^en/i.test(v.lang); })[0] || null;
  }
  if (synth) { pickVoice(); synth.onvoiceschanged = pickVoice; }
  var active = null;
  function speakable(node) {
    return (node.textContent || "").replace(/→/g, " gives ").replace(/×/g, " times ").replace(/÷/g, " divided by ")
      .replace(/−/g, " minus ").replace(/²/g, " squared").replace(/³/g, " cubed").replace(/√/g, " root ")
      .replace(/=/g, " equals ").replace(/\s+/g, " ").trim();
  }
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }

  boxes.forEach(function (box) {
    var steps = Array.prototype.slice.call(box.querySelectorAll(".sv-step"));
    var ans = box.querySelector(".sv-ans");
    var parts = steps.concat(ans ? [ans] : []);
    box.classList.add("is-ready");
    var bar = el("div", "sv-bar"); var fill = el("span"); bar.appendChild(fill);
    var ctr = el("div", "sv-ctrl");
    function btn(label, cls, title) { var b = el("button", "sv-b " + (cls || ""), label); b.type = "button"; if (title) b.setAttribute("aria-label", title); ctr.appendChild(b); return b; }
    var play = btn("▶ Play", "sv-play", "Play the explanation");
    var prev = btn("⏮", "", "Previous step");
    var next = btn("⏭", "", "Next step");
    var all = btn("Show all", "", "Show all steps");
    var speed = btn("1×", "", "Speed");
    var mute = btn(synth ? "🔊" : "🔇", "", "Voice on or off");
    var cap = el("p", "sv-cap", synth ? "Press play: each step appears and is read aloud." : "Press play: each step appears one by one.");
    box.insertBefore(ctr, box.querySelector(".sv-steps"));
    box.insertBefore(bar, ctr.nextSibling);
    box.appendChild(cap);

    var idx = -1, playing = false, timer = null, rate = 1, voiceOn = !!synth;
    function render() {
      parts.forEach(function (p, k) { p.classList.toggle("is-shown", k <= idx); p.classList.toggle("is-now", k === idx); });
      fill.style.width = parts.length ? ((idx + 1) / parts.length * 100) + "%" : "0";
      play.textContent = playing ? "⏸ Pause" : (idx >= parts.length - 1 ? "↺ Replay" : "▶ Play");
      if (idx >= 0 && parts[idx]) parts[idx].scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
    function stopAll() { playing = false; clearTimeout(timer); if (synth && active === box) synth.cancel(); }
    function step(k, auto) {
      idx = Math.max(-1, Math.min(parts.length - 1, k));
      render();
      if (!auto || idx < 0) return;
      var text = speakable(parts[idx]);
      var after = function () {
        if (!playing) return;
        if (idx < parts.length - 1) timer = setTimeout(function () { step(idx + 1, true); }, 450);
        else { playing = false; render(); }
      };
      if (voiceOn && synth) {
        synth.cancel(); active = box;
        var u = new SpeechSynthesisUtterance(text); u.rate = rate; if (voice) u.voice = voice; u.lang = voice ? voice.lang : "en-IN";
        u.onend = after; u.onerror = after; synth.speak(u);
      } else {
        timer = setTimeout(after, Math.max(1800, text.length * 55) / rate);
      }
    }
    play.addEventListener("click", function () {
      if (playing) { stopAll(); render(); return; }
      if (active && active !== box && synth) synth.cancel();
      playing = true;
      step(idx >= parts.length - 1 ? 0 : idx + 1, true);
    });
    next.addEventListener("click", function () { stopAll(); step(idx + 1, false); });
    prev.addEventListener("click", function () { stopAll(); step(idx - 1, false); });
    all.addEventListener("click", function () { stopAll(); idx = parts.length - 1; render(); });
    speed.addEventListener("click", function () { rate = rate === 1 ? 1.25 : rate === 1.25 ? 0.8 : 1; speed.textContent = rate + "×"; });
    mute.addEventListener("click", function () { voiceOn = !voiceOn && !!synth; mute.textContent = voiceOn ? "🔊" : "🔇"; if (!voiceOn && synth) synth.cancel(); });
    render();
  });
  window.addEventListener("pagehide", function () { if (synth) synth.cancel(); });
})();
