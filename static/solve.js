/* Prep Library: "Video solution" — every solve block becomes a short animated film in the style of the
   subject intros: a starfield stage, the question as a title card, each step as its own scene (glowing
   step ring, words flying in, numbers and formulas lit up) and a final answer scene with a burst.
   No voice, no outside player: everything is drawn on the student's own device. */
(function () {
  "use strict";
  var boxes = document.querySelectorAll("[data-solve]");
  if (!boxes.length) return;
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function fmt(ms) { var s = Math.max(0, Math.round(ms / 1000)); return Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2); }
  function clip(t, n) { t = t.replace(/\s+/g, " ").trim(); return t.length > n ? t.slice(0, n - 1).replace(/\s+\S*$/, "") + "…" : t; }
  var MATH = /[=→×÷−+√²³Ω%]|\d/;
  var PAL = ["#36e2ff", "#ff9f1c", "#b388ff", "#3ee07a", "#ff5c8a"];

  /* words appear one by one; tokens with numbers or symbols glow */
  function words(host, text, delay0) {
    text.split(/\s+/).forEach(function (w, k) {
      if (!w) return;
      var s = el("span", "sv-w" + (MATH.test(w) ? " sv-m" : ""), w);
      s.style.animationDelay = (delay0 + k * 0.09) + "s";
      host.appendChild(s); host.appendChild(document.createTextNode(" "));
    });
  }

  boxes.forEach(function (box, bi) {
    var stepsEl = Array.prototype.slice.call(box.querySelectorAll(".sv-step .sv-t"));
    var ansEl = box.querySelector(".sv-ans");
    var qEl = box.previousElementSibling;
    var qText = qEl && qEl.tagName === "P" ? qEl.textContent.replace(/^Q\d+\.?\s*(\([^)]*\))?\s*/, "") : "Let's solve it";
    var ansText = ansEl ? Array.prototype.slice.call(ansEl.querySelectorAll("p:not(.sv-ans-h)")).map(function (p) { return p.textContent; }).join(" ") : "";
    var color = PAL[bi % PAL.length];

    /* ---- timeline ---- */
    var narrow = window.innerWidth < 560;
    var scenes = [{ kind: "q", text: clip(qText, narrow ? 150 : 200), d: 4200 }];
    stepsEl.forEach(function (s, k) {
      var t = s.textContent, n = t.split(/\s+/).length;
      scenes.push({ kind: "s", n: k + 1, text: t, d: Math.min(11000, 2600 + n * 260) });
    });
    if (ansText) scenes.push({ kind: "a", text: clip(ansText, narrow ? 170 : 240), d: 6500 });
    var total = 0; scenes.forEach(function (sc) { sc.t0 = total; total += sc.d; });

    /* ---- stage ---- */
    var wrap = el("div", "sv-video"); wrap.style.setProperty("--c", color);
    var stage = el("div", "sv-stage");
    var cv = el("canvas", "sv-cv"); stage.appendChild(cv);
    var layer = el("div", "sv-layer"); stage.appendChild(layer);
    var tag = el("div", "sv-tag", "PREP LIBRARY · VIDEO SOLUTION"); stage.appendChild(tag);
    var big = el("button", "sv-bigplay"); big.type = "button";
    big.setAttribute("aria-label", "Play video solution");
    big.appendChild(el("span", "sv-bp-i", "▶")); big.appendChild(el("span", "sv-bp-t", "Watch the solution · " + fmt(total)));
    stage.appendChild(big);
    wrap.appendChild(stage);

    var bar = el("div", "sv-ctl");
    var pp = el("button", "sv-c", "▶"); pp.type = "button"; pp.setAttribute("aria-label", "Play or pause");
    var track = el("div", "sv-track"); var fill = el("span", "sv-fill"); track.appendChild(fill);
    scenes.forEach(function (sc, k) { if (!k) return; var tick = el("i"); tick.style.left = (sc.t0 / total * 100) + "%"; track.appendChild(tick); });
    var time = el("span", "sv-time", "0:00 / " + fmt(total));
    var spd = el("button", "sv-c sv-sm", "1×"); spd.type = "button"; spd.setAttribute("aria-label", "Speed");
    var txt = el("button", "sv-c sv-sm", "📄 Steps"); txt.type = "button"; txt.setAttribute("aria-label", "Show steps as text");
    var fs = el("button", "sv-c", "⛶"); fs.type = "button"; fs.setAttribute("aria-label", "Full screen");
    [pp, track, time, spd, txt, fs].forEach(function (n) { bar.appendChild(n); });
    wrap.appendChild(bar);
    box.insertBefore(wrap, box.querySelector(".sv-steps"));
    box.classList.add("is-ready");

    /* ---- background: drifting stars + a sweeping light, tinted by the box colour ---- */
    var ctx = cv.getContext("2d"), W = 0, H = 0, dpr = Math.min(2, window.devicePixelRatio || 1), stars = [];
    function size() {
      var r = stage.getBoundingClientRect(); W = r.width; H = r.height;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      stars = []; for (var k = 0; k < 70; k++) stars.push({ x: Math.random() * W, y: Math.random() * H, z: Math.random() * 1 + .2 });
    }
    function paint(ms) {
      if (!W) size();
      ctx.clearRect(0, 0, W, H);
      var g = ctx.createRadialGradient(W * .5, H * .55, 10, W * .5, H * .55, W * .7);
      g.addColorStop(0, "rgba(30,40,90,.55)"); g.addColorStop(1, "rgba(5,8,20,0)");
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      stars.forEach(function (s) {
        var x = (s.x - ms * .012 * s.z) % W; if (x < 0) x += W;
        ctx.globalAlpha = .25 + .5 * s.z; ctx.fillStyle = "#cfe8ff";
        ctx.fillRect(x, s.y, 1.4 * s.z, 1.4 * s.z);
      });
      ctx.globalAlpha = 1;
      var sx = (ms * .18) % (W * 2) - W * .5;
      var lg = ctx.createLinearGradient(sx - 120, 0, sx + 120, 0);
      lg.addColorStop(0, "rgba(255,255,255,0)"); lg.addColorStop(.5, color + "22"); lg.addColorStop(1, "rgba(255,255,255,0)");
      ctx.fillStyle = lg; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = color + "33"; ctx.lineWidth = 1;
      for (var y = H * .82; y < H; y += 9) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    }

    /* ---- scenes ---- */
    var shown = -1;
    function render(k) {
      if (k === shown) return; shown = k;
      layer.textContent = "";
      var sc = scenes[k]; if (!sc) return;
      var sceneEl = el("div", "sv-scene sv-" + sc.kind);
      if (sc.kind === "q") {
        sceneEl.appendChild(el("div", "sv-kicker", "QUESTION"));
        var qt = el("div", "sv-qtext"); words(qt, sc.text, .35); sceneEl.appendChild(qt);
        sceneEl.appendChild(el("div", "sv-sub", (scenes.length - (ansText ? 2 : 1)) + " steps · let's think it through"));
      } else if (sc.kind === "s") {
        var ring = el("div", "sv-ring");
        ring.innerHTML = '<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44"/></svg>';
        ring.appendChild(el("b", null, String(sc.n)));
        sceneEl.appendChild(ring);
        var right = el("div", "sv-right");
        right.appendChild(el("div", "sv-kicker", "STEP " + sc.n + " OF " + (scenes.length - (ansText ? 2 : 1))));
        var st = el("div", "sv-stext"); words(st, sc.text, .45); right.appendChild(st);
        sceneEl.appendChild(right);
      } else {
        for (var r = 0; r < 3; r++) { var ring2 = el("span", "sv-burst"); ring2.style.animationDelay = (r * .25) + "s"; sceneEl.appendChild(ring2); }
        sceneEl.appendChild(el("div", "sv-kicker", "✓ ANSWER"));
        var at = el("div", "sv-atext"); words(at, sc.text, .5); sceneEl.appendChild(at);
        sceneEl.appendChild(el("div", "sv-sub", "Full model answer is written below ↓"));
      }
      layer.appendChild(sceneEl);
      var r2 = sceneEl.querySelector(".sv-ring circle");
      if (r2) r2.style.animationDuration = (sc.d / rate / 1000) + "s";
    }

    var t = 0, playing = false, last = 0, raf = 0, rate = 1, started = false;
    function sceneAt(ms) { for (var k = scenes.length - 1; k >= 0; k--) if (ms >= scenes[k].t0) return k; return 0; }
    function ui() {
      fill.style.width = (t / total * 100) + "%";
      time.textContent = fmt(t) + " / " + fmt(total);
      pp.textContent = playing ? "❚❚" : (t >= total ? "↺" : "▶");
      wrap.classList.toggle("is-playing", playing);
    }
    function frame(now) {
      if (!playing) return;
      t += (now - last) * rate; last = now;
      if (t >= total) { t = total; playing = false; }
      render(sceneAt(Math.min(t, total - 1)));
      if (!still) paint(t);
      ui();
      if (playing) raf = requestAnimationFrame(frame);
    }
    function play() {
      if (t >= total || !started) { if (t >= total) t = 0; shown = -1; }
      started = true; big.hidden = true; playing = true; last = performance.now();
      boxes.forEach(function (o) { if (o !== box && o._pause) o._pause(); });
      raf = requestAnimationFrame(frame);
    }
    function pause() { playing = false; cancelAnimationFrame(raf); ui(); }
    box._pause = pause;
    function seek(ms) { t = Math.max(0, Math.min(total - 1, ms)); shown = -1; render(sceneAt(t)); paint(t); started = true; big.hidden = true; ui(); }

    big.addEventListener("click", play);
    stage.addEventListener("click", function (e) { if (e.target === big || big.contains(e.target)) return; if (started) playing ? pause() : play(); });
    pp.addEventListener("click", function () { playing ? pause() : play(); });
    track.addEventListener("click", function (e) {
      var r = track.getBoundingClientRect(); seek((e.clientX - r.left) / r.width * total);
    });
    spd.addEventListener("click", function () { rate = rate === 1 ? 1.5 : rate === 1.5 ? .75 : 1; spd.textContent = rate + "×"; });
    txt.addEventListener("click", function () { box.classList.toggle("show-steps"); });
    fs.addEventListener("click", function () {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (wrap.requestFullscreen) wrap.requestFullscreen();
    });
    wrap.tabIndex = 0;
    wrap.addEventListener("keydown", function (e) {
      if (e.key === " " || e.key === "k") { e.preventDefault(); playing ? pause() : play(); }
      else if (e.key === "ArrowRight") seek(t + 5000);
      else if (e.key === "ArrowLeft") seek(t - 5000);
    });
    window.addEventListener("resize", function () { W = 0; if (!playing) paint(t); });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { es.forEach(function (en) { if (!en.isIntersecting && playing) pause(); }); }).observe(wrap);
    }
    render(0); paint(0); ui();
  });
})();
