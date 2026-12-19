/* Prep Library home: subjects orbit the heading like planets. Tap one and a rocket flies to it,
   then the subject's own intro plays and its page opens. */
(function () {
  "use strict";
  var hero = document.querySelector(".hero--orbit");
  if (!hero) return;
  var orbit = hero.querySelector(".ob-orbit");
  var chips = Array.prototype.slice.call(orbit.querySelectorAll(".ob-chip"));
  var calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var wide = function () { return innerWidth >= 760; };

  /* ---------- phones: a gliding row (the chips are doubled for a seamless loop) ---------- */
  chips.forEach(function (c) {
    var d = c.cloneNode(true); d.setAttribute("aria-hidden", "true"); d.tabIndex = -1; d.classList.add("ob-dup"); orbit.appendChild(d);
  });

  /* ---------- laptops: an elliptical orbit with depth ---------- */
  var angle = 0.3, paused = false, last = performance.now();
  orbit.addEventListener("pointerover", function (e) { if (e.target.closest(".ob-chip")) paused = true; });
  orbit.addEventListener("pointerout", function (e) { if (e.target.closest(".ob-chip")) paused = false; });
  orbit.addEventListener("focusin", function () { paused = true; });
  orbit.addEventListener("focusout", function () { paused = false; });
  function place(now) {
    var dt = Math.min(64, now - last); last = now;
    if (wide()) {
      var r = hero.getBoundingClientRect(), w = r.width, h = r.height;
      var cx = w / 2, cy = h * .5, rx = Math.min(w * .47, 640), ry = h * .46, n = chips.length;
      if (!paused && !calm && !flying) angle += dt * 0.00006;
      chips.forEach(function (c, i) {
        var a = angle + i / n * Math.PI * 2, depth = (Math.sin(a) + 1) / 2;
        c.style.transform = "translate(" + (cx + rx * Math.cos(a)).toFixed(1) + "px," + (cy + ry * Math.sin(a)).toFixed(1) + "px) translate(-50%,-50%) scale(" + (.72 + depth * .48).toFixed(3) + ")";
        c.style.opacity = (.5 + depth * .5).toFixed(2);
        c.style.zIndex = Math.round(depth * 10);
      });
    } else chips.forEach(function (c) { c.style.transform = ""; c.style.opacity = ""; c.style.zIndex = ""; });
    requestAnimationFrame(place);
  }
  requestAnimationFrame(place);

  /* ---------- the rocket ---------- */
  var flying = false;
  orbit.addEventListener("click", function (e) {
    var chip = e.target.closest(".ob-chip");
    if (!chip || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault(); e.stopImmediatePropagation();
    if (flying) return;
    var slug = chip.getAttribute("data-slug"), href = chip.href;
    try { sessionStorage.removeItem("pl-intro-" + slug); } catch (er) {}   // the intro always plays after a rocket trip
    if (calm) { location.href = href; return; }
    flying = true; paused = true;
    chip.classList.add("is-target");

    var t = chip.getBoundingClientRect(), tx = t.left + t.width / 2, ty = t.top + t.height / 2;
    var search = hero.querySelector(".hero-search"), sr = search ? search.getBoundingClientRect() : null;
    var sx = innerWidth / 2, sy = sr ? sr.top + sr.height / 2 : innerHeight - 60;
    if (!wide()) { sx = innerWidth / 2; sy = Math.min(innerHeight - 40, t.top - 160); }
    var mx = (sx + tx) / 2 + (tx > sx ? -1 : 1) * 160, my = Math.min(sy, ty) - 220;

    var color = getComputedStyle(chip).getPropertyValue("--c").trim() || "#ff9f1c";
    var layer = document.createElement("div"); layer.className = "rk-layer"; layer.style.setProperty("--c", color);
    var rocket = document.createElement("div"); rocket.className = "rk"; rocket.textContent = "🚀";
    layer.appendChild(rocket); document.body.appendChild(layer);

    var D = 1050, t0 = null, lastPuff = 0;
    function bez(a, b, c, k) { return (1 - k) * (1 - k) * a + 2 * (1 - k) * k * b + k * k * c; }
    function step(now) {
      if (t0 === null) t0 = now;
      var k = Math.min(1, (now - t0) / D), e2 = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      var x = bez(sx, mx, tx, e2), y = bez(sy, my, ty, e2);
      var k2 = Math.min(1, e2 + .02), nx = bez(sx, mx, tx, k2), ny = bez(sy, my, ty, k2);
      var ang = Math.atan2(ny - y, nx - x) * 180 / Math.PI + 45;      // the emoji points up-right
      rocket.style.transform = "translate(" + x + "px," + y + "px) translate(-50%,-50%) rotate(" + ang + "deg) scale(" + (1 + Math.sin(k * Math.PI) * .5) + ")";
      if (now - lastPuff > 28) {                                       // exhaust trail
        lastPuff = now;
        var p = document.createElement("i"); p.className = "rk-puff";
        p.style.left = x + "px"; p.style.top = y + "px";
        layer.appendChild(p); setTimeout(function () { p.remove(); }, 700);
      }
      if (k < 1) requestAnimationFrame(step);
      else arrive();
    }
    function arrive() {
      rocket.remove();
      var boom = document.createElement("div"); boom.className = "rk-boom";
      boom.style.left = tx + "px"; boom.style.top = ty + "px"; layer.appendChild(boom);
      var warp = document.createElement("div"); warp.className = "rk-warp";
      warp.style.setProperty("--x", tx + "px"); warp.style.setProperty("--y", ty + "px");
      layer.appendChild(warp);
      setTimeout(function () { location.href = href; }, 520);
    }
    requestAnimationFrame(step);
  }, true);
  window.addEventListener("pageshow", function () {
    flying = false; paused = false;
    document.querySelectorAll(".rk-layer").forEach(function (n) { n.remove(); });
    chips.forEach(function (c) { c.classList.remove("is-target"); });
  });
})();
