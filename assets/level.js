/* Prep Library: "What are you studying?" — the level picker, the menu switch, and the student's own subjects.
   The choice is kept on this device only (localStorage); no account. */
(function () {
  "use strict";
  var root = document.body.getAttribute("data-root") || "";
  var KEY = "pl-level";
  function get() { try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { return null; } }
  function save(l) { try { localStorage.setItem(KEY, JSON.stringify(l)); } catch (e) {} }
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }

  var ENTRANCE = ["law-constitutional-1", "law-constitutional-2", "law-contract-1", "law-torts", "law-bns", "law-bnss", "law-bsa"];
  function filter(level, all) {
    if (!level) return [];
    return all.filter(function (s) {
      switch (level.dept) {
        case "school":
          if (s.dept !== "school" || s.klass !== level.klass) return false;
          return !level.stream || !s.streams.length || s.streams.indexOf(level.stream) >= 0;
        case "law":
          if (s.dept !== "law") return false;
          return level.track !== "entrance" || s.group === "Entrance and judiciary" || ENTRANCE.indexOf(s.slug) >= 0;
        case "mbbs":
          return s.dept === "mbbs" && (!level.phase || s.group.indexOf("Phase " + level.phase) === 0);
        case "global":
          return !!s.gl;
        default:
          return s.dept === level.dept;
      }
    });
  }
  function label(l) {
    if (!l) return "📚 Choose level";
    if (l.dept === "school") return "🎒 Class " + l.klass + (l.stream ? " · " + l.stream.replace("Science ", "") : "");
    if (l.dept === "upsc") return "🏛️ UPSC";
    if (l.dept === "law") return "⚖️ Law · " + (l.track === "entrance" ? "CLAT & Judiciary" : "LLB");
    if (l.dept === "mbbs") return "🩺 MBBS · Phase " + l.phase;
    if (l.dept === "personality") return "🌱 Personality Development";
    if (l.dept === "global") return "🌍 Global Scholars";
    return "📚 Choose level";
  }
  window.PrepLevel = { get: get, filter: filter, label: label };

  /* ---------- the picker ---------- */
  var STEP1 = [
    { t: "Class 9", i: "9", s: "Maths · Science · SST · English", go: { dept: "school", klass: "9" } },
    { t: "Class 10", i: "10", s: "Board year", go: { dept: "school", klass: "10" } },
    { t: "Class 11", i: "11", s: "PCM · PCB · Commerce · Humanities", next: "stream11" },
    { t: "Class 12", i: "12", s: "Board year · all streams", next: "stream12" },
    { t: "UPSC", i: "🏛️", s: "Civil Services · GS · CSAT · optionals", go: { dept: "upsc" } },
    { t: "Law", i: "⚖️", s: "LLB · CLAT · Judiciary", next: "law" },
    { t: "MBBS", i: "🩺", s: "Phase 1 · 2 · 3", next: "mbbs" },
    { t: "Personality Development", i: "🌱", s: "Communication · interviews · focus", go: { dept: "personality" } },
    { t: "Global Scholars Desk", i: "🌍", s: "For students in any country", go: { dept: "global" } }
  ];
  function streams(k) {
    return [["Science PCM", "⚛️", "Physics · Chemistry · Maths"], ["Science PCB", "🧬", "Physics · Chemistry · Biology"],
            ["Commerce", "💼", "Accountancy · Business · Economics"], ["Humanities", "🏛️", "History · Pol. Sci. · Geography"]]
      .map(function (x) { return { t: x[0], i: x[1], s: x[2], go: { dept: "school", klass: k, stream: x[0] } }; });
  }
  var STEPS = {
    stream11: { q: "Class 11: which stream?", items: streams("11") },
    stream12: { q: "Class 12: which stream?", items: streams("12") },
    law: { q: "Law: what are you preparing for?", items: [
      { t: "LLB", i: "🎓", s: "3-year or 5-year law degree", go: { dept: "law", track: "llb" } },
      { t: "CLAT & Judiciary", i: "👨‍⚖️", s: "Entrance and judicial services exams", go: { dept: "law", track: "entrance" } }] },
    mbbs: { q: "MBBS: which phase?", items: [
      { t: "Phase 1", i: "🦴", s: "Anatomy · Physiology · Biochemistry", go: { dept: "mbbs", phase: "1" } },
      { t: "Phase 2", i: "🧫", s: "Pathology · Pharmacology · Microbiology · Forensic", go: { dept: "mbbs", phase: "2" } },
      { t: "Phase 3", i: "🩺", s: "Clinical subjects", go: { dept: "mbbs", phase: "3" } }] }
  };
  var box = null;
  function open(first) {
    if (box) return;
    box = el("div", "lvl"); box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "What are you studying?");
    var card = el("div", "lvl-card"); box.appendChild(card);
    function draw(stepKey) {
      card.textContent = "";
      var step = stepKey ? STEPS[stepKey] : { q: first ? "Welcome! What are you studying?" : "What are you studying?", items: STEP1 };
      var head = el("div", "lvl-head");
      if (stepKey) { var back = el("button", "lvl-back", "← Back"); back.type = "button"; back.onclick = function () { draw(null); }; head.appendChild(back); }
      head.appendChild(el("h2", null, step.q));
      head.appendChild(el("p", null, stepKey ? "You can change this any time from the menu." : "We'll show your subjects first. You can still explore every department."));
      card.appendChild(head);
      var grid = el("div", "lvl-grid" + (step.items.length <= 4 ? " lvl-grid--few" : ""));
      step.items.forEach(function (it, n) {
        var b = el("button", "lvl-opt"); b.type = "button"; b.style.setProperty("--d", n * 40 + "ms");
        b.appendChild(el("span", "lvl-i", it.i)); b.appendChild(el("b", null, it.t)); b.appendChild(el("small", null, it.s));
        b.onclick = function () { if (it.next) draw(it.next); else choose(it.go); };
        grid.appendChild(b);
      });
      card.appendChild(grid);
      var foot = el("div", "lvl-foot");
      var skip = el("button", "lvl-skip", first ? "Just exploring →" : "Close"); skip.type = "button";
      skip.onclick = function () { if (first) try { localStorage.setItem("pl-level-skip", "1"); } catch (e) {} close(); };
      foot.appendChild(skip); card.appendChild(foot);
      var f = card.querySelector(".lvl-opt"); if (f) f.focus({ preventScroll: true });
    }
    function choose(l) { save(l); apply(l); close(); }
    function close() {
      if (!box) return;
      box.classList.add("is-out"); var b = box; box = null;
      setTimeout(function () { b.remove(); }, 300);
      document.removeEventListener("keydown", esc);
      window.dispatchEvent(new CustomEvent("pl-level-done"));
    }
    function esc(e) { if (e.key === "Escape") close(); }
    document.addEventListener("keydown", esc);
    box.addEventListener("click", function (e) { if (e.target === box) close(); });
    draw(null);
    document.body.appendChild(box);
    requestAnimationFrame(function () { box.classList.add("is-in"); });
  }

  /* ---------- apply the level to the page ---------- */
  var all = null;
  function load() { return all ? Promise.resolve(all) : fetch(root + "subjects.json").then(function (r) { return r.json(); }).then(function (d) { all = d; return d; }); }
  function apply(l) {
    document.querySelectorAll("[data-lvl-label]").forEach(function (n) { n.textContent = label(l); });
    window.dispatchEvent(new CustomEvent("pl-level", { detail: l }));
    var grid = document.querySelector("[data-my-grid]");
    if (!grid) return;
    load().then(function (d) {
      var list = filter(l, d);
      var title = document.querySelector("[data-my-title]"), sub = document.querySelector("[data-my-sub]");
      grid.textContent = "";
      if (!l || !list.length) {
        var e = el("button", "my-empty", "📚 Choose your class or exam"); e.type = "button"; e.setAttribute("data-open-level", ""); grid.appendChild(e);
        return;
      }
      if (title) title.textContent = "Your subjects · " + label(l).replace(/^\S+\s/, "");
      if (sub) sub.textContent = list.length + " subjects for you. Tap one to open it.";
      list.forEach(function (s, i) {
        var a = el("a", "my-tile"); a.href = root + "subjects/" + s.slug + "/"; a.setAttribute("data-slug", s.slug); a.setAttribute("data-total", s.ch || 0); a.style.setProperty("--c", s.color); a.style.setProperty("--d", Math.min(i, 20) * 25 + "ms");
        a.appendChild(el("span", "my-ico", s.icon)); a.appendChild(el("b", null, s.short));
        a.appendChild(el("small", null, s.ch ? s.ch + " chapters" + (s.n ? " · " + s.n + (s.n === 1 ? " entry" : " entries") : "") : s.n ? s.n + (s.n === 1 ? " entry" : " entries") : "Notes coming soon"));
        grid.appendChild(a);
      });
      if (window.PrepProgress) window.PrepProgress.tiles();
    });
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-open-level]");
    if (t) { e.preventDefault(); open(false); }
  });
  window.PrepLevel.open = open;
  var lv = get();
  apply(lv);
  var skipped = false; try { skipped = !!localStorage.getItem("pl-level-skip"); } catch (e) {}
  if (!lv && !skipped && document.body.classList.contains("home")) setTimeout(function () { open(true); }, 500);
})();
