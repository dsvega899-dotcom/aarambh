/* School page: class tabs and the stream filter (Class 11 and 12). */
(function () {
  "use strict";
  /* department pages: filter by group */
  var dchips = document.querySelector(".dept-chips");
  if (dchips) dchips.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    dchips.querySelectorAll("button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
    var g = b.getAttribute("data-group");
    document.querySelectorAll(".subj-group[data-group]").forEach(function (sec) { sec.hidden = !!g && sec.getAttribute("data-group") !== g; });
  });
  var tabs = document.querySelectorAll(".cls-tab"), panels = document.querySelectorAll(".cls-panel");
  if (!tabs.length) return;
  function show(k) {
    tabs.forEach(function (t) { var on = t.getAttribute("data-cls") === k; t.classList.toggle("is-on", on); if (on) t.setAttribute("aria-current", "true"); else t.removeAttribute("aria-current"); });
    panels.forEach(function (p) { p.hidden = p.getAttribute("data-cls") !== k; if (!p.hidden) { p.classList.remove("is-in"); void p.offsetWidth; p.classList.add("is-in"); } });
    try { localStorage.setItem("pl-class", k); } catch (e) {}
  }
  function fromHash() {
    var m = /^#class-(9|10|11|12)$/.exec(location.hash);
    var k = m ? m[1] : null;
    if (!k) try { k = localStorage.getItem("pl-class"); } catch (e) {}
    show(k || "10");
  }
  tabs.forEach(function (t) {
    t.addEventListener("click", function (e) {
      e.preventDefault();
      var k = t.getAttribute("data-cls");
      history.replaceState(null, "", "#class-" + k); show(k);
    });
  });
  addEventListener("hashchange", fromHash);
  fromHash();
  document.querySelectorAll(".stream-chips").forEach(function (box) {
    var grid = box.parentNode.querySelector(".subj-grid");
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      box.querySelectorAll("button").forEach(function (x) { x.classList.toggle("is-on", x === b); });
      var st = b.getAttribute("data-stream");
      grid.querySelectorAll(".subj").forEach(function (c) {
        c.hidden = !!st && (c.getAttribute("data-streams") || "").split("|").indexOf(st) < 0;
      });
      try { localStorage.setItem("pl-stream", st); } catch (er) {}
    });
    try { var saved = localStorage.getItem("pl-stream"); if (saved) { var sb = box.querySelector('[data-stream="' + saved.replace(/"/g, "") + '"]'); if (sb) sb.click(); } } catch (er) {}
  });
})();
