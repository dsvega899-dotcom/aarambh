/* Prep Library: live "Library progress" app. Reads the site's own subjects.json (no outside requests),
   counts complete subjects, shows a countdown to the next builder run and an estimate per department. */
(function () {
  "use strict";
  var app = document.querySelector("[data-progress-app]");
  if (!app) return;
  var root = document.body.getAttribute("data-root") || "../";
  var PER_DAY = 8;
  var ORDER = ["school", "upsc", "law", "mbbs", "personality", "global"];
  var NAMES = { school: "🎒 School (Class 9–12)", upsc: "🏛️ UPSC", law: "⚖️ Law", mbbs: "🩺 MBBS", personality: "🌱 Personality", global: "🌍 Global Scholars Desk" };
  var KR = { "10": 0, "12": 0, "11": 1, "9": 2 };
  function q(s) { return app.querySelector(s); }
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function fmtDate(d) { return d.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric", timeZone: "Asia/Kolkata" }); }

  /* builder runs at minute 57 of every third UTC hour (6:27, 9:27 … IST) */
  function nextRun(now) {
    var d = new Date(now); d.setUTCMinutes(57, 0, 0);
    for (var i = 0; i < 8; i++) {
      if (d.getUTCHours() % 3 === 0 && d > now) return d;
      d = new Date(d.getTime() + 3600000);
    }
    return d;
  }
  function tick() {
    var now = new Date(), n = nextRun(now), s = Math.max(0, Math.round((n - now) / 1000));
    var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), sec = s % 60;
    q("[data-pg-clock]").textContent = String(h).padStart(2, "0") + ":" + String(m).padStart(2, "0") + ":" + String(sec).padStart(2, "0");
  }
  tick(); setInterval(tick, 1000);

  fetch(root + "subjects.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (subs) {
    var done = subs.filter(function (s) { return s.ch > 0; });
    var total = subs.length, pct = total ? done.length / total * 100 : 0;
    q("[data-pg-done]").textContent = done.length + " / " + total;
    q("[data-pg-left]").textContent = total - done.length;
    q("[data-pg-ch]").textContent = done.reduce(function (a, s) { return a + s.ch; }, 0);
    q("[data-pg-pct]").textContent = (pct < 10 ? pct.toFixed(1) : Math.round(pct)) + "%";
    var ring = q("[data-pg-ring]"), C = 2 * Math.PI * 52;
    ring.style.strokeDasharray = C; ring.style.strokeDashoffset = C;
    requestAnimationFrame(function () { requestAnimationFrame(function () { ring.style.strokeDashoffset = C * (1 - Math.max(pct, .6) / 100); }); });

    /* the builder's queue: School (Class 10 & 12, then 11, then 9), UPSC, Law, MBBS, Personality, Global */
    var queue = [];
    ORDER.forEach(function (d) {
      var list = subs.filter(function (s) { return s.dept === d && !s.ch; });
      if (d === "school") list.sort(function (a, b) { return (KR[a.klass] ?? 3) - (KR[b.klass] ?? 3); });
      queue = queue.concat(list);
    });
    q("[data-pg-next]").textContent = queue.length ? queue[0].name : "Everything is complete 🎉";

    var box = q("[data-pg-depts]"), pos = 0, now = Date.now();
    ORDER.forEach(function (d) {
      var all = subs.filter(function (s) { return s.dept === d; }), dn = all.filter(function (s) { return s.ch > 0; }).length;
      var left = all.length - dn; pos += left;
      var eta = left ? fmtDate(new Date(now + pos / PER_DAY * 864e5)) : "Complete ✅";
      var row = el("div", "pgx-row");
      row.appendChild(el("span", "pgx-name", NAMES[d] || d));
      var bar = el("span", "pgx-bar"), fill = el("i"); bar.appendChild(fill); row.appendChild(bar);
      row.appendChild(el("span", "pgx-n", dn + " / " + all.length));
      row.appendChild(el("span", "pgx-eta", left ? "≈ " + eta : eta));
      box.appendChild(row);
      setTimeout(function () { fill.style.width = Math.max(all.length ? dn / all.length * 100 : 0, dn ? 2 : 0) + "%"; }, 80);
    });

    var rec = q("[data-pg-recent]"); rec.textContent = "";
    done.sort(function (a, b) { return (b.done || "").localeCompare(a.done || ""); }).slice(0, 8).forEach(function (s) {
      var a = el("a", "ms-row"); a.href = root + "subjects/" + s.slug + "/";
      a.appendChild(el("b", null, (s.icon || "📚") + " " + s.name));
      a.appendChild(el("span", null, s.ch + " chapters" + (s.done ? " · " + fmtDate(new Date(s.done)) : "")));
      rec.appendChild(a);
    });
    if (!done.length) rec.appendChild(el("p", "empty", "The first subjects are on their way."));
  }).catch(function () { q("[data-pg-next]").textContent = "could not load (check your connection)"; });
})();
